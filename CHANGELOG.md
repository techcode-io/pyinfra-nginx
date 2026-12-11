# Changelog

All notable changes to this project are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added

- `install(version=...)` and `DEFAULT_VERSION` (`1.30.9`): the nginx version to install from the
  `nginx.org` repository, held in place with an apt pin (`/etc/apt/preferences.d/nginx`) so a
  plain `apt upgrade` doesn't drift it. Changing it upgrades or downgrades nginx and restarts the
  service; the install is skipped when the `NginxVersion` fact already matches.
- A Dependabot++ workflow bumping `DEFAULT_VERSION` to the latest `nginx.org` stable release
  (`uv run poe project:upgrade`).

### Changed

- `install()` no longer tracks the latest `nginx.org` release: it installs `DEFAULT_VERSION`
  unless a `version` is given.

## [0.1.0] - 2026-12-01

First public release.

### Added

- `install()`: an idempotent pyinfra deploy function adding the official `nginx.org` apt
  repository (DEB822 format) for the target's Debian codename, auto-detected from
  `/etc/os-release`, installing the latest `nginx`, rendering a tuned `nginx.conf`/`http.conf`
  (async I/O thread pool, gzip, buffer/timeout tuning, open file cache, JSON access logs),
  bootstrapping a self-signed default certificate, enabling a catch-all default vhost and cleaning
  up the Debian-packaged default layout.
- Keyword arguments to tune the base configuration (worker connections, client body/header
  buffers and timeouts, gzip, `server_tokens`, ...), with `DEFAULT_*` constants.
- A Cloudflare real-ip include for vhosts to opt into, and `cloudflare_ip_allowlist` (off by
  default) defining `$is_cloudflare_allowed` from Cloudflare's IP ranges, plus
  `cloudflare_ip_allowlist_extra_cidrs` for extra allowed networks.
- `add_vhost()` / `remove_vhost()`: render a caller-owned Jinja2 vhost template into
  `sites-available/`, symlink it into `sites-enabled/`, and reload nginx only when something
  changed.
- Example vhost templates under `examples/`: a general-purpose reverse proxy and a
  Cloudflare-restricted origin.
- `uninstall()`: stops and disables the service, then removes the package, apt repository,
  signing key and base configuration, keeping every vhost.
- `NginxVersion`, a pyinfra fact reading the installed version.
- Support for Python 3.12 to 3.15, managing Debian hosts running systemd.

[Unreleased]: https://github.com/techcode-io/pyinfra-nginx/compare/0.1.0...HEAD
[0.1.0]: https://github.com/techcode-io/pyinfra-nginx/releases/tag/0.1.0
