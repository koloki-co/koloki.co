# Agent instructions

This repository combines Koloki's consultancy and hosting pages with Practical Discourse, a free, independent guide for forum operators. Read the [migration checks](spec/koloki-migration.md) before changing the commercial pages, URLs or publication settings.

Read the [README](README.md), [recipe standard](spec/recipe-standard.md), [Demo authoring workflow](spec/demo-authoring.md), [roadmap](roadmap.md) and [house style](https://github.com/pacharanero/house-style) before editing.

- Keep draft and verified recipes clearly distinct. Never infer a successful test from a build, screenshot or administrator's view alone.
- Every link the browser creates from a **Your forum** placeholder (`<code data-forum-path>`) must use `target="_blank"` and `rel="noopener noreferrer"`. Open the reader's forum in a new tab so they keep their place in the walkthrough. Leave the path copyable until they set a forum URL.
- Link to useful sources such as pull requests, issues and release notes using words that already describe the change, as in “when it [renamed them](https://github.com/discourse/discourse/pull/38319)”. The sentence should read naturally without the link. Mention the source’s name or number only when readers need it for the task.
- Koloki Demo (`https://demo.koloki.co`, `dsc` alias `koloki-demo`) is authorised for tutorial admin operations. Use dedicated fictional fixtures and clean up changes; never use real member data, production credentials or client exports. Ask before touching another live forum. Cite official references rather than reproducing them.
- Humans choose the tutorial and presentation. Once chosen, the agent researches, runs and verifies the walkthrough, captures and checks its own screenshots, writes the page and cleans up. Stop if the required access or safe rollback is missing.
- Preview with `s/docs`. Before committing, run `s/check-docs-nav`, `.venv/bin/zensical build --clean --strict`, `.venv/bin/python -B -m unittest discover -s authoring -p '*_test.py'`, `reuse lint`, `zizmor --offline --strict-collection .` and `git diff --check`. CI repeats these checks and audits workflows with online checks enabled. For site changes also run `.venv/bin/python -B -m unittest discover -s tests` against the built site locally.
- Start from the public `main` of `koloki-co/koloki.co`. Commit validated changes locally and use a branch and PR for publication. Ask before creating a remote, pushing, publishing, changing DNS or contacting people. The [original Practical Discourse history](spec/koloki-migration.md#repository-handover) contains private research. Never merge or push that history. Review all outgoing commits and keep forum research in the private workspace. The Pages deployment is a separate manual action after approval.

## Publicity

- Owner: Koloki Ltd. SPDX holder: Marcus Baw and Koloki Ltd.
- No project channel has been selected. Suggest an announcement when the public launch is approved; never publish one without approval.
