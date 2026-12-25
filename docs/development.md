# Build and test

<!-- agent-hint
covers: source map, npm scripts, tests, build output, browser storage keys, browser agent tools
source: package.json, scripts/build-site.mjs, .github/workflows/pages.yml, dist/app.mjs, test/
generated: no
verify: python3 docs/check_examples.py
see: AGENTS.md
-->

This page is for a contributor. It tells you where the code is and how to check a change.

## Source map

`dist/` holds the source files of the website, not build output. The build writes `dist/client/`.

| File | What it does |
| --- | --- |
| `dist/app.mjs` | Screens, navigation, review and install page |
| `dist/journey.mjs` | Question order and progress stages |
| `dist/flow.mjs` | Effects of the answers on the recipe |
| `dist/scenario.mjs` | Recipe checks, setup links and `scenario.yaml` |
| `dist/recipe-code.mjs` | The 16-character setup code |
| `dist/short-setup.mjs` | Command, download script and expiry |
| `dist/prerequisites.mjs` | The "Before you install" screen |
| `dist/draft.mjs` | Saved answers in the browser |
| `dist/install-progress.mjs` | Status polling and progress rules |
| `dist/post-install.mjs` | Progress, recovery and post-install views |
| `dist/i18n.mjs` | Translation of the wizard text |
| `server/node-api.mjs` | HTTP API |
| `server/node-database.mjs` | SQLite and migrations |
| `server/node-server.mjs` | Listener |
| `server/home-assistant.mjs` | Home Assistant handoff |
| `server/relay/server/worker.mjs` | Records and installer events |
| `scripts/build-site.mjs` | Website build |

`server/relay/` holds the relay code with its own [notice](../server/relay/NOTICE).

## Commands

| Script | Command |
| --- | --- |
| `npm test` | `node --test test/*.test.mjs` |
| `npm start` | `python3 -m http.server 4187 --directory dist --bind 127.0.0.1` |
| `npm run build` | `node scripts/build-site.mjs` |
| `npm run start:api` | `node server/node-server.mjs` |

Run `npm ci` first. The CI workflow also runs the download-script tests, which need `pytest`:

```bash
python -m pytest -q test/test_export_safety.py
```

Three variables enable more checks:

| Variable | Effect |
| --- | --- |
| `DASH_BIN` | Also runs the shell tests with this `dash` |
| `OVOS_LAUNCHER_ROOT` | Compares the setup code with `v2.sh` of an ovos-start-launcher checkout |
| `OVOS_RELAY_ROOT` | Compares the reviewed bootstrap fixture with the modules in this folder, for example `server/relay` |

The tests in [test/optional-dnf/](../test/optional-dnf/README.md) are manual dependency-solver checks. CI does not run them.

## Build output

The build writes these entries to `dist/client/`: `.nojekyll`, `CNAME`, `app.mjs`, `assets`, `index.html`, `locales`, `style.css` and `theme.js`. It bundles the modules into `app.mjs` and `theme.js` with esbuild. It does not publish the two original demo JPEG files. It first makes `dist/demo-thumbnails.mjs` from them.

The version in `package.json` is also in the `?v=` query of the entry files in `dist/index.html` and of the catalogs in `dist/i18n.mjs`.

## Browser storage

The website stores these items in `localStorage`. None of them holds Home Assistant data.

| Key | Content |
| --- | --- |
| `ovos.wizard.draft.v1` | Answers and navigation of the current setup |
| `ovos-start-browser-v1` | The private credential that reads your installation records |
| `ovos.theme.v1` | Light or dark theme |
| `ovos.trivia.v1` | Facts that were shown |

If you clear the browser storage, you lose access to earlier progress. The installation on the device is not affected. A link with a setup in it has priority over the saved draft, unless the browser history entry belongs to that draft.

## Browser agent tools

If the browser has `document.modelContext`, the page registers two tools. `read_ovos_setup` returns the choices. `configure_ovos_setup` sets all the choices and returns the scenario and the setup link. Neither tool installs anything.

## Contribute

Open a pull request against `dev`. The [workflow](../.github/workflows/pages.yml) runs the tests and the build on each pull request.

---
[← Prev](api.md) · [Home](index.md) · [Next →](assets.md)
