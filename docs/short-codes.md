# Install command and expiry

<!-- agent-hint
covers: setup code, install command, expiry, downloads, scenario.yaml, setup links, preview mode, what the bootstrap does
source: dist/recipe-code.mjs, dist/short-setup.mjs, dist/preview.mjs, dist/app.mjs, server/relay/server/launch.mjs, server/relay/server/launch-errors.mjs
generated: no
verify: python3 docs/check_examples.py
see: docs/api.md
-->

This page tells you what the install command does and how long it works.

## The setup code

The wizard stores the recipe in a code of 16 characters, in four groups: `XXXX-XXXX-XXXX-XXXX`. The alphabet is Crockford Base32. The code holds the format version, the 15 recipe fields, the issue time and a CRC-8 checksum. The checksum finds typing errors. It does not authenticate the code. The code holds no secrets.

A code is valid for one hour from the issue time. A copy, a download, a reload or a shared link does not move that limit. After the limit, your choices stay, and a button copies a fresh command with a fresh code.

## The install command

The command has this form. The last part is a capability of 22 characters that the API issues for your setup.

```text
curl -qfsS -m120 https://installer.openvoiceos.org/s/<capability> | sh
```

The wizard gives a command only if all of these are true: the API answers, you confirmed the tools, you passed the statistics question, the code is valid and the page is not a preview. If you added Home Assistant, the wizard must also save its data first. If the browser cannot write the clipboard, the wizard shows the command in a selected text field.

Keep the command private. The capability stays in the shell history, and it can give the saved Home Assistant data to one device.

The command downloads a short shell script from the API. The script is one compound command in parentheses, so a partial download does not run. The script does these steps:

1. It downloads the launcher from a fixed commit of [ovos-start-launcher](https://github.com/OpenVoiceOS/ovos-start-launcher), over HTTPS only, into memory.
2. It stops if the download fails or is empty.
3. It stops if there is no terminal for the installer prompts.
4. It starts the launcher with your code and a device token. The token can send status and get the Home Assistant data one time. It cannot read status.

If the code is expired or unknown, the downloaded script prints a message and stops with exit status 1.

The launcher checks the code and the one-hour limit again. It gets the `main` branch of [ovos-installer](https://github.com/OpenVoiceOS/ovos-installer), writes `~/.config/ovos-installer/scenario.yaml` and runs the installer with `sudo`. It removes this scenario after the installer stops. It keeps a backup of an earlier scenario file.

## Download a script or the scenario

The panel "Advanced settings" has two downloads.

| File | What it is |
| --- | --- |
| `ovos-<device>-setup.sh` | Run it on the device with `sh ovos-<device>-setup.sh`. It gets the same bootstrap into a private temporary folder, checks its shell syntax, runs it and removes the folder. |
| `scenario.yaml` | The installer scenario for your recipe. It does not set the language. |

The script needs the same confirmation and the same valid code as the command.

## Setup link

The setup link is `https://start.openvoiceos.org/#setup=<code>`. It opens your choices on a different computer. It also opens an expired code, so that you can copy a fresh command. It does not contain a capability, so a different browser gets its own installation record. The wizard also reads the longer `#v=1` and `#v=2` links.

## Preview mode

A page on `localhost`, a loopback address or a `file:` address is a preview. So is a page with `<meta name="ovos-preview" content="simulated">`. A preview gives no install command and no script. It shows a link to the live wizard with your choices.

---
[← Prev](device-check.md) · [Home](index.md) · [Next →](install-progress.md)
