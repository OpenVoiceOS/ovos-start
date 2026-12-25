# Assets, credits and licenses

<!-- agent-hint
covers: source and license of each bundled artwork, font, icon, audio file and logo
source: dist/assets/, dist/icons.mjs, dist/assets/distributions/provenance.json, docs/icon-sources.json, docs/hardware-references.json
generated: no
verify: python3 docs/check_examples.py
see: README.md
-->

This page records where each asset comes from and under which terms. Read it before you add or replace a file in `dist/assets/`. The code is licensed under Apache-2.0. That license does not cover third-party marks.

## OpenVoiceOS identity and fonts

| File | Source and terms |
| --- | --- |
| `dist/assets/ovos-logo.svg` | The unmodified [official logo](https://www.openvoiceos.org/images/logo.svg). The source has no license statement for the logo. It identifies OpenVoiceOS, and no ownership is claimed |
| `dist/assets/inter-latin.woff2` | The [Inter font](https://www.openvoiceos.org/_next/static/media/83afe278b6a6bb3c-s.p.2bn3s6zvc0dyp.woff2) as the official site serves it, [SIL Open Font License](../dist/assets/Inter-LICENSE.txt) |
| `dist/assets/inter-italic-latin.woff2` | A Latin subset of [Inter Italic from Google Fonts](https://fonts.gstatic.com/s/inter/v20/UcCM3FwrK3iLTcvneQg7Ca725JhhKnNqk4j1ebLhAm8SrXTc2dthjQ.ttf), the same license |
| `ngi.png` | The unmodified NLnet Foundation and NGI Zero Commons logo, also in [ovos-spec-tools](https://github.com/OpenVoiceOS/ovos-spec-tools/blob/dev/ngi.png). It links to the [funding page](https://nlnet.nl/project/OpenVoiceOS/). Trademark rights stay with the owners. SHA-256 `2c1360e8d4579c62d72efff7353a9425cff33bb591858654be1c98eab8c1fb9c` |

## Icons

| Set | Use | Terms |
| --- | --- | --- |
| [Material Symbols Rounded](https://github.com/google/material-design-icons/tree/737e3324305806514d7909874fa1818ae1808232) | Interface icons in `dist/icons.mjs` and `dist/index.html` | [Apache-2.0](../dist/assets/icon-licenses/material-symbols-LICENSE.txt) |
| [Simple Icons](https://github.com/simple-icons/simple-icons/tree/98820a4dc8c363ca72fa2c0d294ea4a0a9bba75d) | Home Assistant, Python and Docker marks | [CC0-1.0](../dist/assets/icon-licenses/simple-icons-LICENSE.txt), with the [brand disclaimer](../dist/assets/icon-licenses/simple-icons-DISCLAIMER.txt) |
| Drawings of this repository | Pause, speaker, microphone, calendar and timer icons | Apache-2.0 |
| [Devicon](https://github.com/devicons/devicon/tree/7330accdbc47e2dc0c19789a48533c4a3c50fe58/icons) | Windows, Apple and Linux marks in `dist/assets/platform/` | [MIT](../dist/assets/platform/LICENSE) |
| [flag-icons 7.3.2](https://github.com/lipis/flag-icons/tree/v7.3.2/flags/1x1) | Flags in `dist/assets/flags/` | [MIT](../dist/assets/flags/LICENSE) |

[icon-sources.json](icon-sources.json) records the source URL and hash of the upstream icons. A flag shows the region of a language preset. It does not show a nationality.

## Distribution marks

The marks in `dist/assets/distributions/` name the Linux systems in the menu. They do not show endorsement. [provenance.json](../dist/assets/distributions/provenance.json) records the source, license, change and hash of each mark. Where no asset license is known, the file says so. The trademarks stay with their owners. **Zorin marks are registered trademarks of Zorin Technology Group Ltd.** The folder also has the license texts for the [Fedora](../dist/assets/distributions/fedora-LICENSE.txt), [EndeavourOS](../dist/assets/distributions/endeavouros-LICENSE.txt) and [Simple Icons](../dist/assets/distributions/simple-icons-LICENSE.txt) sources.

## Artwork

| File | Source |
| --- | --- |
| `dist/assets/devices.png` | A generated concept sheet. The page uses the computer and server pictures. The prompts are in [artwork-prompts.json](artwork-prompts.json) |
| `dist/assets/hardware-pi.png` | A generated drawing after the [Raspberry Pi 5 announcement](https://www.raspberrypi.com/news/introducing-raspberry-pi-5/) |
| `dist/assets/hardware-mark1.png` | A generated drawing after the [Mark I designer](https://derickschweppe.com/mycroft-ai-mark-i) and [OSHWA](https://certification.oshwa.org/exemplar/us000049.html) |
| `dist/assets/hardware-mark2.png` | A generated drawing after the [Mark II designer](https://derickschweppe.com/mycroft-ai-mark-ii) |
| `dist/assets/hardware-devkit.png` | A generated drawing after the Mark II designer and a [DevKit assembly guide](https://www.instructables.com/Mycroft-Mark-II-Developer-Kit-Assembly/) |
| `dist/assets/hardware-jetson.png` | A generated drawing after the [Jetson Orin Nano developer kit](https://developer.nvidia.com/blog/develop-ai-powered-robots-smart-vision-systems-and-more-with-nvidia-jetson-orin-nano-developer-kit/) |
| `dist/assets/wizard-hat.webp` | A generated illustration of a sorcerer's hat. It is not an official Disney asset |

The drawings identify the hardware. They are not assembly diagrams or photographs. The prompts and references are in [hardware-prompts.json](hardware-prompts.json) and [hardware-references.json](hardware-references.json). The reference photographs are not in the repository.

## Greeting

The face on the first screen is original SVG artwork in `dist/welcome.mjs`. Its proportions follow the [Mark I front plate drawing](https://github.com/MycroftAI/hardware-mycroft-mark-1/tree/b7cf3e0f52d69d1f1e12ea5336f70a2fcb963a1d/Plastics/Laser%20cut). The [enclosure firmware](https://github.com/MycroftAI/enclosure-mark1/blob/8f4dd29f4cb82f3979ba678ca9dcb48de3c45ab0/src/enclosure.ino) confirms the 12-LED eyes and the 32×8 mouth. No firmware code or CAD path is copied.

`dist/assets/mark1-welcome.mp3` is synthetic speech from [Mimic 1](https://github.com/MycroftAI/mimic1/tree/adf655da0399530ac1b586590257847eb61be232), voice `ap`. The voice is by Alan Pope. The file is not a recording of him who says this sentence. The upstream [COPYING file](https://github.com/MycroftAI/mimic1/blob/adf655da0399530ac1b586590257847eb61be232/COPYING#L9-L33) lists the `ap` voice data as "No License Information", so this audio has no assigned license. `dist/assets/mark1-welcome-envelope.json` holds the loudness of the audio for the mouth animation.

## Video pictures

`dist/assets/coffee-demo.jpg` and `dist/assets/ai-demo.jpg` are the unchanged YouTube previews of two OpenVoiceOS videos: [coffee automation](https://www.youtube.com/watch?v=PRzGxmTCFb0) and [AI assistant](https://www.youtube.com/watch?v=C_xS87EbsiM). They are not newly licensed artwork.

---
[← Prev](development.md) · [Home](index.md)
