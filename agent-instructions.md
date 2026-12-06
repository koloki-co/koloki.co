# Agent instructions

Practical Discourse is an independent, task-based guide for forum operators. The first version is a local preview, not a public service or a mirror of Discourse Meta.

Read the [README](README.md), [recipe standard](spec/recipe-standard.md), [roadmap](roadmap.md) and [house style](https://github.com/pacharanero/house-style) before editing.

- Keep draft and verified recipes clearly distinct. Never infer a successful test from a build, screenshot or administrator's view alone.
- Use fictional examples and a disposable forum. Never use real member data, production credentials or client exports. Cite official reference material rather than reproducing it.
- Preview with `s/docs`. Before committing, run `s/check-docs-nav`, `.venv/bin/zensical build --clean --strict`, `reuse lint`, `zizmor --offline --strict-collection .` and `git diff --check`. CI repeats the build, nav and licence checks and audits workflows with online checks enabled.
- Commit validated changes locally to `main`. Ask before creating a remote, pushing, enabling Pages, contacting people, posting a video or changing any live forum. Use Solo branch protection when a remote is approved, and review the tier before deployment or opening contributions.

## Publicity

- Owner: Koloki Ltd. SPDX holder: Marcus Baw and Koloki Ltd.
- No project channel has been selected. Suggest an announcement when the public launch is approved; never publish one without approval.
