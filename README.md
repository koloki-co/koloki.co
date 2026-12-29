# Koloki and Practical Discourse

Koloki's consultancy and managed hosting site with Practical Discourse, its free, independent guide for forum administrators. The combined site uses one Zensical build. The existing [koloki.co](https://koloki.co/) deployment stays live until the first approved release.

## Quick start

From the repository root, with Python 3.13 and Bash:

```sh
python3.13 -m venv .venv
.venv/bin/python -m pip install --require-hashes -r requirements.txt
s/docs
```

`s/docs` opens a local preview on the first free port in 8000–8030. Use `s/docs --no-open` to keep it in the terminal. Run `s/check-docs-nav` and `.venv/bin/zensical build --clean --strict` before sharing a draft.

For a fixed preview address, run `s/docs --no-open -a localhost:8017`. Try both routes:

1. Start on the [Koloki homepage](http://localhost:8017/), find the [hosting offer](http://localhost:8017/discourse-hosting/) and check the enquiry link.
2. Open [Practical Discourse](http://localhost:8017/practical-discourse/) and [choose a walkthrough](http://localhost:8017/practical-discourse/#walkthroughs-to-try-on-a-test-forum). Use a disposable Discourse forum with a test administrator and ordinary test members. **Your forum** saves the address in that browser.

The preview expects the site at the root of the host. `site_url` sets the canonical URLs and sitemap. The [Pages workflow](.github/workflows/pages.yml) publishes only `site/` when a maintainer manually runs **Publish Koloki** on `main` in `koloki-co/koloki.co-website`. A push alone does not deploy the combined site. See the [migration checks and rollback instructions](spec/koloki-migration.md) before the first release.

## Verify the private-category recipe

After the quick start, install the authoring tools and run the rehearsal:

```sh
.venv/bin/python -m pip install --require-hashes -r authoring/requirements.txt
.venv/bin/python -m playwright install chromium
s/verify-private-category
```

This requires the pinned Discourse Docker image already present on Marcus's workstation and a free port at `127.0.0.1:18765`. It starts a fresh, local-only forum, creates fictional users, checks category and topic access in separate browsers, and removes the test data and container. It does not use Koloki Demo accounts, send email or load a forum backup. It prints the path to the screenshots and `verification.json` under `.private/captures/`. See the [authoring workflow](spec/demo-authoring.md#local-private-category-rehearsal) for scope and troubleshooting. Building the documentation site does not require Docker or Playwright.

## Contributing

Start with the [guide introduction](docs/practical-discourse.md), the [roadmap](roadmap.md) and the [recipe standard](spec/recipe-standard.md). Use original examples and test them on a disposable forum. Do not copy private forum content, client material or Meta articles into guides.

For agent-led walkthroughs, use Koloki's [Discourse CLI (`dsc`)](https://dsc.koloki.co/) for version and admin/API checks, and `s/demo` for browser inspection and screenshot capture on [Koloki Demo](https://demo.koloki.co/). See the [Demo authoring workflow](spec/demo-authoring.md) for setup, access and evidence requirements. Neither tool is required to build the docs.

Edit the [commercial homepage](docs/index.md) and [hosting page](docs/discourse-hosting.md) in `docs/`. Their HTML sections use a [shared template](overrides/koloki.html) and [Koloki stylesheet](docs/stylesheets/koloki.css). Keeping the sections in the source pages lets Zensical index them alongside the guides. Both layouts use the [help link](overrides/partials/contact-help.html).

Zensical 0.1.5 is the only direct build dependency. It provides navigation, search and local preview from Markdown. The build uses the [official PyPI release](https://pypi.org/project/zensical/0.1.5/) and a hashed lock. Markdown remains portable if the generator changes. After reviewing an update in `requirements.in`, regenerate with `uv pip compile --generate-hashes --universal --python-version 3.13 --no-header requirements.in -o requirements.txt` and rerun the checks.

The site follows [dsc](https://dsc.koloki.co/) for reading navigation, [clincalc](https://ohtf.github.io/clincalc/) for system, light and dark modes, and RCPCH's growth chart docs for Git-derived edit dates. The footer uses Koloki's approved light and dark SVGs from the designer repository. The header places the transparent Koloki mark on a teal background in both themes.

After building the site, run `.venv/bin/python -B -m unittest discover -s tests` with the [local Playwright setup](spec/demo-authoring.md#tools). These tests serve the built site locally and check navigation, internal links, search, theme switching and **Your forum** without contacting a Discourse instance.

## Licence

Original guide and project documentation is [CC BY-SA 4.0](LICENSES/CC-BY-SA-4.0.txt); scripts and build configuration are [MIT](LICENSES/MIT.txt). Copyright Marcus Baw and Koloki Ltd. The [Koloki marks](LICENSES/LicenseRef-Koloki-Brand.txt) and [imported commercial pages, styling, quotes, web fonts and imagery](LICENSES/LicenseRef-Koloki-Website.txt) retain separate terms. Confirm permissions before sharing the repository or publishing. This project is independent of Discourse's publisher.
