# Practical Discourse

An independent guide to running a Discourse forum, maintained by Koloki Ltd. This is a local pilot, not a published site.

## Quick start

From the repository root, with Python 3.13 and Bash:

```sh
python3.13 -m venv .venv
.venv/bin/python -m pip install --require-hashes -r requirements.txt
s/docs
```

`s/docs` opens a local preview on the first free port in 8000–8030. Use `s/docs --no-open` to keep it in the terminal. Run `s/check-docs-nav` and `.venv/bin/zensical build --clean --strict` before sharing a draft.

## Contributing

Start with the [reader's home page](docs/index.md), the [roadmap](roadmap.md) and the [recipe standard](spec/recipe-standard.md). Use original examples and test them on a disposable forum. Do not copy client material or Meta articles into the repo.

Zensical 0.1.5 is the only direct build dependency. It provides navigation, search and local preview from Markdown. The build uses the [official PyPI release](https://pypi.org/project/zensical/0.1.5/) and a hashed lock. Markdown remains portable if the generator changes. After reviewing an update in `requirements.in`, regenerate with `uv pip compile --generate-hashes --universal --python-version 3.13 --no-header requirements.in -o requirements.txt` and rerun the checks.

## Licence

Original writing is [CC BY-SA 4.0](LICENSES/CC-BY-SA-4.0.txt); scripts and build configuration are [MIT](LICENSES/MIT.txt). Copyright Marcus Baw and Koloki Ltd. Links to upstream material do not change its licence. This project is not affiliated with Discourse's publisher.
