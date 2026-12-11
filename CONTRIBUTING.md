# Contributing

Thanks for helping improve `pyinfra-nginx`! Bug reports, ideas and pull requests are
welcome on [GitHub](https://github.com/techcode-io/pyinfra-nginx).

## Setup

You need [Python](https://www.python.org/downloads/) 3.12 or newer and
[uv](https://docs.astral.sh/uv/). The end-to-end tests also need [Podman](https://podman.io/docs).

1. Clone the repository:
   ```shell
   git clone https://github.com/techcode-io/pyinfra-nginx
   cd pyinfra-nginx
   ```
2. Install the dependencies and the pre-commit hooks:
   ```shell
   uv sync
   uv run poe env:configure
   ```

## Workflow

| Task | Command | What it does |
|---|---|---|
| Lint | `uv run poe lint` | Lints the project code with `ruff`. |
| Format | `uv run poe fmt` | Formats the project code with `ruff`. |
| Test | `uv run poe test` | Runs the test suite with `pytest`, deploying against a real systemd container through Podman. |
| Upgrade | `uv run poe project:upgrade` | Bumps the default nginx version to the latest `nginx.org` stable release. |

The end-to-end tests skip when Podman isn't installed or its machine isn't running (on macOS, run
`podman machine start` first).

## Before opening a pull request

- Run `uv run poe lint` and `uv run poe test`: the CI runs the tests on Python 3.12 to 3.15.
- Start commit titles with `build`, `ci`, `docs`, `feat`, `fix`, `perf`, `refactor`, `test`, `chore` or `release`, followed by a colon: `gitlint` checks it.
- Add user-facing changes to the `## [Unreleased]` section of [`CHANGELOG.md`](CHANGELOG.md).
