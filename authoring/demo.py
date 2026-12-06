# SPDX-FileCopyrightText: 2026 Marcus Baw and Koloki Ltd
# SPDX-License-Identifier: MIT
"""Inspect and capture Koloki Demo; helpers for trusted walkthrough scripts."""

import argparse
from contextlib import contextmanager
from datetime import UTC, datetime
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
from urllib.parse import urlsplit


ORIGIN = "https://demo.koloki.co"
HOST = "demo.koloki.co"
FORUM = "koloki-demo"
ROLES = ("anonymous", "admin", "member", "non-member")
ROOT = Path(__file__).resolve().parents[1]


def same_origin(url):
    parsed = urlsplit(url)
    return (parsed.scheme, parsed.netloc) == ("https", HOST)


def demo_url(path):
    if (
        not path.startswith("/")
        or path.startswith("//")
        or "\\" in path
        or any(ord(char) < 32 for char in path)
    ):
        raise ValueError("Use a root-relative Demo path such as /categories.")
    return ORIGIN + path


def slug(value):
    if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", value):
        raise ValueError("Use a lowercase, hyphen-separated capture name.")
    return value


def dsc_json(*args):
    if not shutil.which("dsc"):
        raise ValueError("Install dsc from https://github.com/koloki-co/dsc.")
    result = subprocess.run(
        ["dsc", *args, "--format", "json"], capture_output=True, text=True, timeout=30
    )
    if result.returncode:
        raise ValueError(f"dsc {args[0]} failed; check the local Demo configuration.")
    try:
        return json.loads(result.stdout)
    except json.JSONDecodeError:
        raise ValueError(f"dsc {args[0]} did not return JSON.") from None


def demo_version():
    # dsc list reads local configuration; refuse a mismatched alias before querying it.
    matches = [row for row in dsc_json("list") if row.get("name") == FORUM]
    if len(matches) != 1 or matches[0].get("baseurl", "").rstrip("/") != ORIGIN:
        raise ValueError(f"Configure dsc alias {FORUM} for {ORIGIN} before continuing.")
    build = dsc_json("version", FORUM)
    if build.get("discourse") != FORUM or not build.get("version"):
        raise ValueError("dsc did not report the Demo version.")
    return {"version": build["version"], "commit": build.get("commit")}


def fixture_state(role):
    path = ROOT / ".private" / "demo-auth" / f"{role}.json"
    if path.resolve() != path or not path.is_file() or path.stat().st_mode & 0o077:
        raise ValueError(f"Supply dedicated Demo state at {path} (mode 0600).")
    try:
        state = json.loads(path.read_text(encoding="utf-8"))
        if not all(cookie["domain"] == HOST for cookie in state["cookies"]) or not all(
            origin["origin"] == ORIGIN for origin in state["origins"]
        ):
            raise ValueError
    except (KeyError, TypeError, ValueError):
        raise ValueError(f"The Demo {role} storage state must contain only Demo cookies and origins.") from None
    return state


def check_user(user, role):
    if user.get("username", "").lower() != f"pd-{role}":
        raise ValueError(f"Expected the dedicated pd-{role} Demo account.")
    if role == "admin" and user.get("admin") is not True:
        raise ValueError("The Demo admin fixture is not an administrator.")
    if role != "admin" and any(user.get(key) for key in ("staff", "admin", "moderator")):
        raise ValueError(f"The Demo {role} fixture must not be staff.")


@contextmanager
def demo_page(browser, role="anonymous", *, allow_writes=False):
    """Yield a fresh Playwright page. Use write mode only in a trusted Demo scenario."""
    if role not in ROLES:
        raise ValueError("Unknown Demo role.")
    context = browser.new_context(
        viewport={"width": 1440, "height": 1000},
        device_scale_factor=1,
        locale="en-GB",
        service_workers="block",
        storage_state=fixture_state(role) if role != "anonymous" else None,
    )
    try:
        def route_request(route):
            request = route.request
            if same_origin(request.url) and (allow_writes or request.method in {"GET", "HEAD"}):
                route.continue_()
            else:
                route.abort()

        context.route("**/*", route_request)
        context.route_web_socket("**/*", lambda socket: socket.close())
        if role != "anonymous":
            response = context.request.get(demo_url("/session/current.json"), max_redirects=0)
            if not response.ok:
                raise ValueError(f"The Demo {role} session is missing or expired.")
            check_user(response.json().get("current_user", {}), role)
        yield context.new_page()
    finally:
        context.close()


def require_demo(page):
    if not same_origin(page.url):
        raise ValueError("The browser is no longer on Koloki Demo.")


def save_capture(page, name, role, build, crop=None):
    """Stage a screenshot and its provenance; do not treat either as verification."""
    require_demo(page)
    slug(name)
    target = page.locator(crop) if crop else page
    if crop:
        box = target.bounding_box()
        if not box or box["width"] <= 2 or box["height"] <= 2:
            raise ValueError("The crop is hidden or is a screen-reader-only element.")
    contents = target.screenshot(animations="disabled", caret="hide")
    require_demo(page)
    parent = ROOT / ".private" / "captures"
    parent.mkdir(parents=True, exist_ok=True, mode=0o700)
    if parent.resolve() != parent:
        raise ValueError("Capture staging must not be a symlink.")
    folder = Path(tempfile.mkdtemp(prefix=f"{name}-", dir=parent))
    image = folder / f"{name}.png"
    image.write_bytes(contents)
    record = {
        "page": urlsplit(page.url).path,
        "role": role,
        "discourse": build,
        "captured_at": datetime.now(UTC).isoformat(),
        "image": image.name,
    }
    (folder / "capture.json").write_text(json.dumps(record, indent=2) + "\n", encoding="utf-8")
    return image


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("inspect", "capture"))
    parser.add_argument("path", help="root-relative path on Koloki Demo")
    parser.add_argument("--role", choices=ROLES, default="anonymous")
    parser.add_argument("--ready", required=True, help="wait for this visible selector")
    parser.add_argument("--crop", help="limit the screenshot or accessibility tree to this selector")
    parser.add_argument("--name", default="demo", help="slug for the staged screenshot")
    args = parser.parse_args()

    from playwright.sync_api import Error, sync_playwright

    try:
        url = demo_url(args.path)
        slug(args.name)
        build = demo_version() if args.action == "capture" else None
        with sync_playwright() as playwright, playwright.chromium.launch() as browser:
            with demo_page(browser, args.role) as page:
                response = page.goto(url, wait_until="domcontentloaded")
                require_demo(page)
                if response is None or not response.ok:
                    raise ValueError("Demo did not return a successful page response.")
                page.locator(args.ready).wait_for(state="visible")
                require_demo(page)
                if args.action == "inspect":
                    print(page.locator(args.crop or "body").aria_snapshot())
                else:
                    print(save_capture(page, args.name, args.role, build, args.crop).relative_to(ROOT))
    except Error:
        # Playwright errors can include action logs, URLs and page content.
        print("Demo browser step failed. Check Chromium, the session, path and selectors.", file=sys.stderr)
        return 1
    except (ValueError, OSError, subprocess.TimeoutExpired) as error:
        print(error, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
