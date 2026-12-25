# OVOS Start

<!-- agent-hint
covers: what the web wizard does, how a user installs OpenVoiceOS with it, developer quickstart, documentation table
source: dist/app.mjs, dist/scenario.mjs, dist/short-setup.mjs, server/node-api.mjs, package.json
generated: no
verify: python3 docs/check_examples.py
see: docs/index.md
-->

OVOS Start is a web wizard for [OpenVoiceOS](https://www.openvoiceos.org/). It asks about your device and your voice options. It gives you one install command and shows the progress of the installation.

**[Open the wizard](https://start.openvoiceos.org/)**

## Install OpenVoiceOS with the wizard

You need a device with a supported 64-bit system and access to its terminal. Supported targets are Linux devices, Apple Silicon Macs with macOS 15 or later, and Windows with Ubuntu in WSL2.

1. Choose your language and your device.
2. Make the device ready as the wizard tells you, then answer its questions.
3. Confirm that the required tools are installed. Then copy the install command.
4. Paste the command in the terminal of the device and press Enter. The command is valid for one hour.
5. Keep the wizard open. It shows the progress, then the results of the speaker and microphone checks.

A setup that you make in the wizard uses the alpha channel. It does not flash an SD card and it does not install an operating system.

The command starts [ovos-start-launcher](https://github.com/OpenVoiceOS/ovos-start-launcher). The launcher runs [ovos-installer](https://github.com/OpenVoiceOS/ovos-installer) with your choices. If a tracked installation fails, the launcher tells the installer to upload a filtered error report without a question. See [installation progress](docs/install-progress.md#failure-and-retry).

## Develop

This repository holds the website (`dist/`) and its progress API (`server/`). It is not a Python package and it is not an OVOS plugin. Use a Node.js version that satisfies `engines` in [package.json](package.json).

```bash
npm ci
npm test
npm run build
npm start
```

`npm start` serves the source files on `http://127.0.0.1:4187` with `python3 -m http.server`. A page on a local address is a preview: it does not give install commands. See [build and test](docs/development.md).

## Documentation

| Page | What you get there |
| --- | --- |
| [Guide index](docs/index.md) | All the pages of this repository, in reading order |
| [Wizard questions and choices](docs/recommendations.md) | What the wizard asks and what each answer changes |
| [Install command and expiry](docs/short-codes.md) | The command, the downloads and the one-hour limit |
| [Host the API and the website](docs/self-hosting.md) | Configuration, deployment and backups |
| [Assets, credits and licenses](docs/assets.md) | Sources of the artwork, fonts, icons and audio |
| [OpenVoiceOS technical manual: ovos-installer](https://openvoiceos.github.io/beta-technical-manual/ovos-installer/) | The installer that the wizard starts, and the wizard in that context |

## Credits

[![Sponsored by NLnet through the NGI0 Commons Fund](./ngi.png)](https://nlnet.nl/project/OpenVoiceOS/)

Supported by [NLnet](https://nlnet.nl/) through the [NGI0 Commons Fund](https://nlnet.nl/commonsfund/), with European Commission funding for the [Next Generation Internet](https://ngi.eu/) programme ([grant 101135429](https://cordis.europa.eu/project/id/101135429)).

## License

The code is licensed under [Apache-2.0](LICENSE). The artwork, fonts and other assets have their own terms: see [assets, credits and licenses](docs/assets.md).
