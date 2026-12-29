# Demo authoring workflow

Koloki chooses the tutorial and how to present it. The agent researches the feature, sets up fictional fixtures, runs the UI steps, verifies the outcome, captures and checks screenshots, writes the page and cleans up. The agent hands back a checked local preview and evidence for any publication decision.

## Tools

- [dsc](https://dsc.koloki.co/) is Koloki's Discourse CLI. Use `dsc version koloki-demo --format json` for the installed version and commit. Use `dsc <command> --help` to find supported API operations, target `koloki-demo` explicitly, and use `--dry-run` before destructive operations. Do not use fleet selectors or a production config in automated jobs.
- `s/demo` wraps Playwright for accessibility-tree inspection and screenshots. The browser runs in a fresh context and the CLI does not issue write requests. Playwright is an authoring dependency, not a Zensical build dependency. Its isolated role contexts and locator-based screenshots are what `dsc` cannot provide.

From the repository root, after creating the README's venv:

```sh
.venv/bin/python -m pip install --require-hashes -r authoring/requirements.txt
.venv/bin/python -m playwright install chromium
s/demo inspect /categories --ready '.category-list' --crop '#main-outlet'
s/demo capture /categories --ready '.category-list' --crop '.category-list thead' --name categories-heading
.venv/bin/python -B -m unittest discover -s authoring -p '*_test.py'
```

The capture prints a local path under `.private/captures/`. Its adjacent `capture.json` records the page path, role, capture time and version. The inspection output contains page text; do not collect it from pages displaying credentials, emails or real member data. Use the [official Playwright docs](https://playwright.dev/python/docs/intro) for setup problems and browser APIs.

## Scope and sessions

The only authorised remote target is `https://demo.koloki.co` (`koloki-demo`). Use dedicated Demo credentials and only fictional users and content. `s/demo` checks that the `dsc` alias resolves to this site. Its browser request filters are guardrails for trusted scripts, not a network sandbox. Do not follow off-site links, use arbitrary URLs, enable integrations, send real email, or touch another forum.

Anonymous sessions need no setup. For signed-in runs, provision dedicated accounts `pd-admin`, `pd-member` and `pd-non-member` and save Demo-only [Playwright storage state](https://playwright.dev/python/docs/auth) as `.private/demo-auth/admin.json`, `member.json` and `non-member.json`. Keep that directory owner-only and each file mode `0600` or stricter. Never copy a personal session, check in state or turn on browser tracing for an authenticated run. The helper rejects an expired session, a username mismatch or an ordinary role with staff privileges. The scenario still has to create and assert any group membership that the walkthrough needs.

## Execute and verify

1. Before mutating anything, record the build, create a run-specific fixture name and plan cleanup. Use run-owned fixtures. For site-wide settings, record the baseline, run one walkthrough at a time and restore it even if a check fails. Stop if rollback is not possible.
2. Write a trusted Playwright scenario using `demo_url`, `demo_page` and `save_capture` from `authoring.demo`. Use explicit `allow_writes=True` only for steps that need to change the Demo site. Use `dsc` for repeatable fixture setup and cleanup where supported; use the browser for the actual clicks the reader will follow. Use role or label locators and wait for the intended UI state before capturing it.
3. Check the actual outcome in the necessary roles, not just in the admin view. Save the exact build and assertion results separately from the screenshots. On failure, clean up, record what failed and keep the page a draft.
4. Inspect each staged image. Crop to the relevant interface, exclude identities and secrets, and copy only publication-ready screenshots to `docs/assets/`. Add meaningful alt text, preview the page and run the repo checks. Verify that cleanup restored the baseline or removed run-owned fixtures.

Anonymous capture works on Koloki Demo. Provisioning and refreshing its dedicated signed-in sessions is still open in the [roadmap](../roadmap.md).

## Local private-category rehearsal

Start with the [README](../README.md#verify-the-private-category-recipe). `s/verify-private-category` only uses Docker via `/var/run/docker.sock` and binds the lab to `127.0.0.1:18765`. It uses the prebuilt Discourse image pinned by ID in `authoring/private_category.py`; it neither builds nor pulls an image. The lab starts with a new database and no copy of the Demo site settings or data. Check each build separately because Koloki Demo can move ahead of the pinned image. On a machine without that image, this run is not yet portable; building the lab from scratch is tracked separately.

The runner creates fresh fictional accounts with an in-memory password, with outgoing email disabled. It uses the UI to create the group and category, reopens the category to check its saved visibility, then exercises the member, non-member and signed-out views. The runner removes its topic, category and group and checks they are no longer active. Docker discards the container and its database even if a check fails. A `verification.json` is written only after the checks and cleanup succeed. Review the staged screenshots before copying anything into the site.

If Docker reports that the image is missing, stop rather than using an unpinned build. If the port or container name is in use, identify what owns it before stopping anything; do not stop another project's container. The browser run can take a few minutes, including Discourse's normal posting delay.
