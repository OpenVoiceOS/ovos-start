# Host the API and the website

<!-- agent-hint
covers: environment variables, systemd unit, files to deploy, database, reverse proxy, website build, changing origins
source: server/node-api.mjs, server/node-server.mjs, server/node-database.mjs, deploy/ovos-start-api.service, .env.example, scripts/build-site.mjs, .github/workflows/pages.yml
generated: no
verify: python3 docs/check_examples.py
see: docs/api.md
-->

This page tells you how to run the progress API and how the website is published. The installation itself runs on the device of the user.

## The API

The API is one Node.js process with a SQLite database. It uses no npm package at run time. Use a Node.js version that satisfies `engines` in [package.json](../package.json). Run it from the repository root:

```bash
node server/node-server.mjs
```

The process listens on `127.0.0.1` only. Put an HTTPS reverse proxy or a tunnel in front of it. `GET /healthz` answers `{"ok":true}` when SQLite answers.

## Configuration

Set these variables in a private environment file of the service. [.env.example](../.env.example) has the values of the public service.

| Variable | Default | Value |
| --- | --- | --- |
| `PUBLIC_ORIGIN` | none, required | The exact HTTPS origin of the API |
| `ALLOWED_ORIGINS` | none, required | 1 to 8 wizard origins, separated by commas |
| `RELAY_ADMIN_KEY` | none, required | A random 32-byte secret as 64 lowercase hexadecimal characters |
| `DATABASE_PATH` | `/var/lib/ovos-start/installs.sqlite` | An absolute file path |
| `PORT` | `8787` | The loopback port |

An origin has no trailing slash, path or wildcard. Keep the secret the same across restarts. With a different secret, a browser cannot read its earlier records, and saved Home Assistant data cannot be decrypted. The API also rejects the status events of a command that was issued before the change and starts after it.

## Files to deploy

Deploy the `server/` folder, and also these four modules from `dist/`: `recipe-code.mjs`, `scenario.mjs`, `recommendations.mjs` and `home-assistant.mjs`. The API uses them to check recipes and the Home Assistant connection data.

## systemd service

[deploy/ovos-start-api.service](../deploy/ovos-start-api.service) expects this layout:

| Item | Path or value |
| --- | --- |
| Service user | `ovos-start` |
| Application | `/opt/ovos-start/current` |
| Node.js | `/opt/ovos-start/node/bin/node` |
| Environment file | `/etc/ovos-start/api.env` |
| Writable folder | `/var/lib/ovos-start` |
| Memory limit | `256M` |

The application files are read-only for the service.

## Database

The database folder must belong to the service user, and no other user can have access to it (mode `0700`). The API sets the database file to mode `0600`. It refuses a symbolic link.

At start, the API applies the SQL files in `server/relay/drizzle/` in one transaction and records a checksum for each. It refuses to start when an applied file differs, or when the database has a migration that the code does not have.

The database uses WAL mode. Back it up with the backup function of SQLite. A copy of only the main file is not a complete backup.

## Proxy rules

- Do not expose the Node.js port to the network.
- The API reads `CF-Connecting-IP` only from a loopback connection, and only to limit request rates. The proxy must replace any value from the client.
- Do not log authorization headers, request bodies or `/s/` paths.
- Do not put an interactive login in front of `/s/`, `/v1/events` or `/v1/homeassistant`. The device cannot answer it.

## The website

The [workflow](../.github/workflows/pages.yml) tests and builds each push to `dev`, then publishes `dist/client` to GitHub Pages. The build writes a `CNAME` file for `start.openvoiceos.org`.

## Run your own copy

The public names are in the source. To use your own, change these places:

| What | Where |
| --- | --- |
| API address of the wizard | `INSTALL_API_URL` in `dist/install-progress.mjs` |
| Origin of the install command | `INSTALL_LINK_ORIGIN` in `dist/short-setup.mjs` |
| Content security policy | `connect-src` in `dist/index.html` |
| Canonical address of the website | `canonical` and `og:url` in `dist/index.html` |
| Live wizard link of a preview | `LIVE_WIZARD_ORIGIN` in `dist/preview.mjs` |
| Website host name | `CNAME` in `scripts/build-site.mjs` |
| Pinned launcher | `LAUNCHER_URL` in `dist/short-setup.mjs` and `server/relay/server/launch.mjs` |
| Callback address of the device | The API address in [ovos-start-launcher](https://github.com/OpenVoiceOS/ovos-start-launcher) |

The public service uses `https://start-api.smartgic.io` for the API and `https://installer.openvoiceos.org` for the install command. The two names must reach the same service and database.

---
[← Prev](localization.md) · [Home](index.md) · [Next →](api.md)
