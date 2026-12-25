# OVOS Start guide

<!-- agent-hint
covers: the pages of this repository in reading order, and the path of one installation
source: dist/app.mjs, dist/short-setup.mjs, server/node-api.mjs
generated: no
verify: python3 docs/check_examples.py
see: README.md
-->

OVOS Start turns a few answers into one install command for OpenVoiceOS, and follows that installation. To install, to run the website locally or to read the license, start at the [README](../README.md).

```mermaid
flowchart LR
    W[Wizard in the browser] -->|setup code| A[Progress API]
    W -->|install command| T[Terminal on the device]
    T -->|fetches the bootstrap| A
    T --> L[ovos-start-launcher]
    L --> I[ovos-installer]
    L -->|fixed status events| A
    A -->|progress| W
```

| Page | What you get there |
| --- | --- |
| [Wizard questions and choices](recommendations.md) | The questions, the speech rules, the optional connections and the recipe fields |
| [Prepare your device](device-check.md) | Targets, supported systems and the commands to run before the installation |
| [Install command and expiry](short-codes.md) | The setup code, the command, the downloads and the setup link |
| [Installation progress and recovery](install-progress.md) | The states, the checkpoints, a failed run and a retry |
| [After the installation](post-install.md) | The speaker and microphone checks, the first questions and the next steps |
| [Languages](localization.md) | The wizard languages and how to maintain the catalogs |
| [Host the API and the website](self-hosting.md) | Service configuration, deployment and backups |
| [HTTP API](api.md) | Endpoints, events, credentials and limits |
| [Build and test](development.md) | Source map, commands, tests and browser storage |
| [Assets, credits and licenses](assets.md) | Sources of the artwork, fonts, icons and audio |
