# Wizard questions and choices

<!-- agent-hint
covers: question order, device cards, speech eligibility, review edits, optional connections, recipe fields and defaults
source: dist/journey.mjs, dist/flow.mjs, dist/scenario.mjs, dist/recommendations.mjs, dist/connections.mjs, dist/app.mjs
generated: no
verify: python3 docs/check_examples.py
see: docs/device-check.md
-->

This page tells you what the wizard asks and what each answer changes. Read it to understand the choices, or before you change them in the code.

## Question order

A greeting screen comes first. It can play a recorded sentence, and you can skip it. Then the wizard asks one question at a time.

```mermaid
flowchart TD
    L[Language] --> D[Device]
    D --> P[Prepare the device]
    P -->|voice device| C[Device details, if necessary]
    P -->|server| S[Setup statistics]
    C --> V[Speech]
    V --> S
    S --> B[Before you install]
    B --> R[Install page]
```

The progress bar shows four stages: Language, Device, Speech and Install. For a server, it marks the Speech stage as not needed.

## Language

The wizard reads the language list of the browser. It takes the first preference that matches a wizard language, or a language of the same family. Without a match it starts in English. The same language is used for the wizard and for the assistant. See [languages](localization.md).

## Device

The cards are Raspberry Pi, Laptop or desktop, Mycroft Mark I, Mycroft Mark II, Mycroft DevKit, Jetson Orin Nano and Home server.

"Laptop or desktop" opens a second question about the operating system: Windows, macOS, Linux or something else. The wizard does not guess the system from the browser, because you can use the wizard on a different computer. The button "Something else?" opens the same question for an unlisted device.

A Home server gets the installer profile `server`. It has no local microphone or speaker, and HiveMind satellites connect to it. The purpose "Link my rooms." gives the same profile to other devices, but not to Mark I, Mark II or DevKit.

| Device id | Name |
| --- | --- |
| `pi` | Raspberry Pi |
| `computer` | Linux computer |
| `mark1` | Mycroft Mark I |
| `mark2` | Mycroft Mark II |
| `devkit` | Mycroft DevKit |
| `jetson` | Jetson Orin Nano |
| `server` | Home server |
| `mac` | Mac |
| `windows` | Windows PC |
| `other` | Other Linux device |

## Device details

The wizard asks for details only if on-device speech is possible for the device and the language.

| Question | Asked for | Effect |
| --- | --- | --- |
| Raspberry Pi model | Raspberry Pi | Only a Pi 5, Pi 500 or Compute Module 5 continues to the RAM question |
| RAM | Laptops, desktops, Jetson, unlisted devices, a Pi 5, an Apple Silicon Mac | Local speech needs "8 GB or more" |
| Processor | Macs (before the RAM question), and other computers with 8 GB or more | Local speech needs ARM64 or Intel or AMD with AVX2 |

"I'm not sure" is a valid answer. It keeps local speech disabled. For a Raspberry Pi or a Jetson, the RAM answer also sets the processor to ARM64.

## Speech

| Choice | Recipe value | Result in `scenario.yaml` |
| --- | --- | --- |
| Use online services | `public` | `speech_engine: public` |
| Use my device | `local` | `speech_engine: local` |
| Let the installer choose | `auto` | No `speech_engine` line |

These options are experimental. "Let the installer choose" is in the panel "Technical details & installer defaults". With online services, your voice and the reply text go to online servers. With local speech, the installer downloads models, and an online backup can still receive your voice.

"Use my device" is disabled for these cases:

- A server.
- Hindi and Kabyle.
- Mycroft Mark I, Mark II and DevKit.
- A Raspberry Pi that is not a Pi 5, Pi 500 or Compute Module 5.
- A Mac that is not Apple Silicon.
- Less than 8 GB of RAM, or unknown RAM.
- An unknown or unsupported processor.

The installer checks the real hardware on the device and can use online services instead.

## Setup statistics

Every installation path shows the switch "Share setup statistics" before the first install command. The switch starts on in a fresh setup. It sets `share_telemetry`. The wizard always writes `share_usage_telemetry: false`. The page links to the [public installation statistics](https://telemetry.smartgic.io/ovos-installer/dashboard/) and to the [list of collected data](https://github.com/OpenVoiceOS/ovos-installer/blob/main/docs/telemetry.md) of the installer.

## Change a choice on the install page

The install page shows your setup. Select an item to edit it.

| Item | Choices |
| --- | --- |
| Device | The device cards |
| Language | The wizard languages |
| Speech | Online services, on device, or installer default |
| Skills | The everyday essentials, plus a few dad jokes, or a blank canvas |
| Use | "Just talk.", "Make it mine." or "Link my rooms." (server) |
| Setup style (under "Advanced settings") | Guided, Tinker or Advanced |
| Installation method (under "Advanced settings") | Python environment or containers |
| Installer diagnostics (under "Advanced settings") | Shared or off |

The Use and Setup style questions are not part of the first pass. A fresh setup uses the everyday essentials. When you change the purpose and you did not select a skill bundle, the wizard derives the skills again. They are off for "Make it mine." and for the Advanced setup style, and on in all other cases.

Mark I, Mark II, DevKit, Mac, Windows and local speech always use a Python environment. A server with containers cannot have the extra skills.

## Optional connections

The install page of a voice device has two optional rows. A server does not have them. The wizard refuses changes after the device starts the installation.

**Home Assistant.** Add the address of your server and a long-lived access token. The address starts with `http://` or `https://`, and it has no user name, query or fragment. The token has 20 to 2048 characters: letters, digits and `.`, `_`, `~` or `-`. The wizard does not contact your server. It sends the values to the API, for a single use by your device, before it gives you the command. See the [API](api.md#home-assistant-handoff).

**AI conversations.** Choose your own model server or an online provider. The launcher asks for the URL, the model and the key in the terminal. Nothing installs a model for you.

## Recipe fields

A recipe is the set of choices. It holds no secrets.

| Field | Default | Values |
| --- | --- | --- |
| `device` | `null` | The device ids above |
| `experience` | `ready` | `ready`, `tinker`, and the server value in `EXPERIENCES` |
| `locale` | `en-us` | The codes in [languages](localization.md) |
| `method` | `virtualenv` | `virtualenv`, `containers` |
| `channel` | `alpha` | `testing`, `alpha` |
| `expertise` | `guided` | `guided`, `tinker`, `expert` |
| `speech` | `auto` | `auto`, `public`, `local` |
| `memory` | `unknown` | `unknown`, `under8`, `8plus` |
| `cpu` | `unknown` | `unknown`, `arm64`, `avx2`, `intel-mac` |
| `piModel` | `unknown` | `unknown`, `older`, `pi5` |
| `llmMode` | `off` | `off`, `local`, `online` |
| `extraSkills` | `false` | `false`, `true` |
| `telemetry` | `true` | `false`, `true` |
| `skills` | `true` | `false`, `true` |
| `homeassistant` | `false` | `false`, `true` |

`validateState` in [scenario.mjs](../dist/scenario.mjs) rejects unknown fields and combinations that the device cannot install. The wizard sets `alpha` when you finish the questions. A setup link that holds `testing` opens with that value. The wizard changes it to `alpha` before it gives a command or a download.

---
[Home](index.md) · [Next →](device-check.md)
