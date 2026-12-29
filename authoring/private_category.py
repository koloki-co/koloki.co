# SPDX-FileCopyrightText: 2026 Marcus Baw and Koloki Ltd
# SPDX-License-Identifier: MIT
"""Run the private-category recipe on a fresh, loopback-only Discourse lab."""

import argparse
from contextlib import contextmanager
from datetime import UTC, datetime
from http.client import HTTPConnection, HTTPException
import json
from pathlib import Path
import re
from secrets import token_urlsafe
import subprocess
import tempfile
from time import monotonic, sleep
from urllib.parse import urlsplit

from playwright.sync_api import expect, sync_playwright

from authoring.demo import ROOT, check_user


DOCKER = ["docker", "--host", "unix:///var/run/docker.sock"]
IMAGE = "sha256:c107dd1d1522cb03c04171455f1188edb370f37e808a7a222f37c057da53beba"
BUILD = {"version": "2026.12.0-latest", "commit": "567de4f2dad888322bbbd45f4d4e98161e514a29"}
PORT = 18765
ORIGIN = f"http://localhost:{PORT}"
GROUP = "event-organisers"
CATEGORY = "Organiser test area"
TITLE = "Fictional planning check"
BODY = "This fictional planning message is visible only to organisers."
REPLY = "This fictional reply confirms that an organiser can reply."
BOOT = """
test ! -e /shared/postgres_data
install -d -o postgres -g postgres -m 0700 /shared/postgres_data
install -d -o postgres -g postgres -m 0775 /shared/postgres_run
sudo -u postgres /usr/lib/postgresql/18/bin/initdb --auth-local=peer --auth-host=scram-sha-256 -D /shared/postgres_data
exec /sbin/boot
"""


def docker(*args, **options):
    return subprocess.run([*DOCKER, *args], check=True, text=True, capture_output=True, **options).stdout.strip()


def wait_for_site():
    deadline = monotonic() + 180
    while monotonic() < deadline:
        conn = HTTPConnection("127.0.0.1", PORT, timeout=3)
        try:
            conn.request("GET", "/categories", headers={"Host": f"localhost:{PORT}"})
            if conn.getresponse().status == 200:
                return
        except (OSError, HTTPException):
            pass
        finally:
            conn.close()
        sleep(2)
    raise RuntimeError("The disposable forum did not start within three minutes.")


@contextmanager
def lab():
    env = {
        # Discourse includes the hostname in its icon sprite path. A port in
        # that path gives a 404 and leaves buttons blank in screenshots.
        "DISCOURSE_HOSTNAME": "localhost",
        "DISCOURSE_PORT": str(PORT),
        "DISCOURSE_LOAD_MINI_PROFILER": "false",
        "DISCOURSE_DISABLE_EMAILS": "yes",
        "DISCOURSE_SKIP_EMAIL_SETUP": "1",
        "DISCOURSE_DEVELOPER_EMAILS": "pd-admin@example.invalid",
        "DISCOURSE_NOTIFICATION_EMAIL": "no-reply@example.invalid",
        "DISCOURSE_SMTP_ADDRESS": "127.0.0.1",
        "DISCOURSE_FORCE_HTTPS": "false",
        "DISCOURSE_DB_HOST": "/var/run/postgresql",
        "PGHOST": "/var/run/postgresql",
        "CREATE_DB_ON_BOOT": "1",
        "MIGRATE_ON_BOOT": "1",
        "UNICORN_WORKERS": "2",
        "UNICORN_SIDEKIQS": "1",
    }
    flags = [item for k, v in env.items() for item in ("--env", f"{k}={v}")]
    try:
        container = docker("run", "--detach", "--pull", "never", "--network", "bridge", "--name",
                           "pd-private-category", "--publish", f"127.0.0.1:{PORT}:80", *flags,
                           "--entrypoint", "/bin/bash", IMAGE, "-ec", BOOT, timeout=30)
    except subprocess.CalledProcessError as error:
        raise RuntimeError(f"Cannot start the pinned local lab: {error.stderr.strip()}") from None
    try:
        wait_for_site()
        commit = docker("exec", container, "git", "-c", "safe.directory=/var/www/discourse", "-C",
                        "/var/www/discourse", "rev-parse", "HEAD", timeout=15)
        if commit != BUILD["commit"]:
            raise RuntimeError("The lab is not on the pinned Discourse build.")
        yield container
    finally:
        docker("rm", "--force", "--volumes", container, timeout=25)
        if docker("ps", "-aq", "--filter", f"id={container}", timeout=10):
            raise RuntimeError(f"Docker did not discard the disposable lab: {container}")


def seed(container, password):
    ruby = f"""
SiteSetting.wizard_enabled = false
SiteSetting.title = 'Practical Discourse Lab'
SiteSetting.login_required = false
SiteSetting.enable_simplified_category_creation = true
raise 'Email is not disabled' unless SiteSetting.disable_emails == 'yes'
%w[pd-admin pd-member pd-non-member].each do |name|
  user = User.create!(username: name, email: "#{{name}}@example.invalid", name: name,
                      password: '{password}', approved: true, trust_level: 1)
  user.activate
  user.grant_admin! if name == 'pd-admin'
end
"""
    try:
        docker("exec", "-i", "-u", "discourse", "-w", "/var/www/discourse", container, "bundle", "exec",
               "rails", "runner", "-", input=ruby, timeout=90)
    except subprocess.CalledProcessError as error:
        message = error.stderr.replace(password, "[redacted]").splitlines()
        raise RuntimeError(f"Fictional accounts could not be provisioned: {' '.join(message[:2])}") from None


def page_for(browser, role, password):
    context = browser.new_context(viewport={"width": 1440, "height": 1000}, service_workers="block")
    context.route("**/*", lambda route: route.continue_() if route.request.url.startswith(ORIGIN + "/") else route.abort())
    context.route_web_socket("**/*", lambda socket: socket.close())
    page = context.new_page()
    page.set_default_timeout(15_000)
    if role == "anonymous":
        return page
    for _ in range(6):
        response = page.goto(ORIGIN + "/login", wait_until="domcontentloaded")
        if response.status != 429:
            break
        sleep(3)
    if not response.ok:
        raise RuntimeError(f"The {role} login page returned HTTP {response.status}.")
    page.locator("#login-account-name").fill(f"pd-{role}")
    page.locator("#login-account-password").fill(password)
    page.locator("#login-button").click()
    page.locator("#login-button").wait_for(state="hidden")
    user = page.request.get(ORIGIN + "/session/current.json", max_redirects=0).json()["current_user"]
    check_user(user, role)
    return page


def post_to(response, path):
    return response.request.method == "POST" and urlsplit(response.url).path.removesuffix(".json") == path


def stage(locator, folder, name):
    locator.screenshot(path=folder / f"{name}.png", animations="disabled")


def setup_category(admin, folder):
    admin.goto(ORIGIN + "/g")
    admin.get_by_role("button", name="New Group", exact=True).click()
    admin.get_by_placeholder("Group name, no spaces, same as username rule").fill(GROUP)
    expect(admin.get_by_role("radio", name="Invite only")).to_be_checked()
    members = admin.locator("#member-selector")
    members.locator("summary").click()
    members.locator("input:visible").fill("pd-member")
    members.locator('[data-value="pd-member"][role="menuitemradio"]').click()
    admin.get_by_role("button", name="Create", exact=True).click()
    admin.wait_for_url(f"**/g/{GROUP}*")
    group = admin.request.get(f"{ORIGIN}/g/{GROUP}.json").json()["group"]

    admin.goto(ORIGIN + "/categories")
    admin.get_by_role("button", name="New category", exact=True).click()
    admin.get_by_role("button", name=re.compile(r"^Discussion ")).click()
    admin.get_by_role("textbox", name="Category name and style").fill(CATEGORY)
    admin.get_by_text("Private", exact=True).click()
    chooser = admin.locator("details.group-chooser")
    chooser.locator("summary").click()
    chooser.locator("input:visible").fill(GROUP)
    chooser.locator(f'[data-value][data-name="{GROUP}"][role="menuitemradio"]').click()
    admin.get_by_role("heading", name="New discussion category").click()
    expect(chooser.locator("summary")).to_contain_text(GROUP)
    stage(admin.locator("#main-outlet .form-kit").first, folder, "select-private-group")
    with admin.expect_response(lambda response: post_to(response, "/categories")) as created:
        admin.get_by_role("button", name="Create category", exact=True).click()
    if not created.value.ok:
        raise RuntimeError(f"Could not create the category: HTTP {created.value.status}.")
    category = created.value.json()["category"]
    url = f"{ORIGIN}/c/{category['slug']}/{category['id']}"
    if not admin.goto(f"{ORIGIN}/c/{category['slug']}/edit/general").ok:
        raise RuntimeError("The category editor could not be reopened.")
    expect(admin.get_by_role("radio", name="Private", exact=True)).to_be_checked()
    expect(admin.locator("details.group-chooser summary")).to_have_text(GROUP)
    return group["id"], category["id"], url


def create_topic(member, category_url):
    if not member.goto(category_url).ok:
        raise RuntimeError("The group member could not open the private category.")
    member.get_by_role("button", name="New Topic", exact=True).click()
    member.locator("#reply-title").fill(TITLE)
    member.locator("#reply-control .d-editor-input").fill(BODY)
    with member.expect_response(lambda response: post_to(response, "/posts")) as created:
        member.get_by_role("button", name="Create Topic", exact=True).click()
    if not created.value.ok:
        raise RuntimeError(f"The group member could not start a topic: HTTP {created.value.status}.")
    member.wait_for_url("**/t/**")
    topic_url = member.url
    topic_id = int(urlsplit(topic_url).path.split("/")[3])
    expect(member.get_by_text(BODY, exact=True)).to_be_visible()
    member.locator(".topic-footer-main-buttons").get_by_role("button", name="Reply", exact=True).click()
    composer = member.locator("#reply-control")
    composer.locator(".d-editor-input").fill(REPLY)
    # A newly created account on this build must wait 30 seconds between posts.
    sleep(31)
    with member.expect_response(lambda response: post_to(response, "/posts")) as posted:
        composer.get_by_role("button", name="Reply", exact=True).click()
    if not posted.value.ok:
        raise RuntimeError(f"The group member could not reply: HTTP {posted.value.status}.")
    expect(member.get_by_text(REPLY, exact=True)).to_be_visible()
    return topic_id, topic_url


def confirm_denied(outsider, category_url, topic_url):
    if not outsider.goto(ORIGIN + "/categories").ok:
        raise RuntimeError("The category directory did not load for the access check.")
    directory = outsider.locator("#main-outlet")
    # Discourse can render the directory as cards or a table. Check a known public
    # category before asserting the private one is absent from the rendered page.
    expect(directory.get_by_role("link", name=re.compile(r"\bGeneral\b")).first).to_be_visible()
    expect(directory.get_by_role("link", name=re.compile(CATEGORY))).to_have_count(0)
    for url in (category_url, topic_url):
        status = outsider.goto(url).status
        if status not in (403, 404):
            raise RuntimeError(f"Expected access to be denied; got HTTP {status}.")
        for text in (CATEGORY, TITLE, BODY, REPLY):
            expect(outsider.get_by_text(text, exact=True)).to_have_count(0)


def remove_fixtures(admin, container, group_id, category_id, topic_id):
    token = admin.request.get(ORIGIN + "/session/csrf.json").json()["csrf"]
    for path in (f"/t/{topic_id}.json", f"/categories/{category_id}.json", f"/admin/groups/{group_id}.json"):
        response = admin.request.delete(ORIGIN + path, headers={"X-CSRF-Token": token}, max_redirects=0)
        if not response.ok:
            raise RuntimeError(f"Could not remove a fixture: {path} returned HTTP {response.status}.")
    counts = docker("exec", "-u", "postgres", container, "psql", "-Atd", "discourse", "-c",
                    f"SELECT (SELECT count(*) FROM topics WHERE id = {int(topic_id)} AND deleted_at IS NULL), "
                    f"(SELECT count(*) FROM categories WHERE id = {int(category_id)}), "
                    f"(SELECT count(*) FROM groups WHERE id = {int(group_id)});", timeout=15)
    if counts != "0|0|0":
        raise RuntimeError("One or more fixtures are still active after deletion.")


def main():
    argparse.ArgumentParser(description=__doc__).parse_args()
    parent = ROOT / ".private" / "captures"
    parent.mkdir(parents=True, mode=0o700, exist_ok=True)
    if parent.resolve() != parent:
        raise RuntimeError("Capture staging must not be a symlink.")
    folder = Path(tempfile.mkdtemp(prefix="private-category-", dir=parent))
    print(f"Evidence staging: {folder.relative_to(ROOT)}", flush=True)
    password = token_urlsafe(30)
    with lab() as container:
        seed(container, password)
        with sync_playwright() as playwright, playwright.chromium.launch() as browser:
            admin = page_for(browser, "admin", password)
            group_id, category_id, category_url = setup_category(admin, folder)
            print("Created the invite-only group and private category; reopened category security.", flush=True)
            member = page_for(browser, "member", password)
            topic_id, topic_url = create_topic(member, category_url)
            print("The ordinary group member read the category, started a topic and replied.", flush=True)
            for role in ("non-member", "anonymous"):
                confirm_denied(page_for(browser, role, password), category_url, topic_url)
                print(f"Denied both direct URLs to {role}.", flush=True)
            remove_fixtures(admin, container, group_id, category_id, topic_id)
            print("Removed the topic, category and group; none remain active in the local database.", flush=True)
    (folder / "verification.json").write_text(json.dumps({
        "discourse": BUILD, "verified_at": datetime.now(UTC).isoformat(),
        "checks": ["admin-category-security", "member-read-create-reply", "non-member-denied",
                   "anonymous-denied", "fixtures-removed", "container-discarded"],
    }, indent=2) + "\n", encoding="utf-8")
    print("Verification passed and the local container was discarded.")


if __name__ == "__main__":
    main()
