# Prepare your device

<!-- agent-hint
covers: target requirements, the "Before you install" screen, supported distributions, package commands, checks on the device
source: dist/prerequisites.mjs, dist/distributions.mjs, dist/handoff.mjs, dist/preparation.mjs
generated: no
verify: python3 docs/check_examples.py
see: docs/short-codes.md
-->

This page tells you what your device needs before the installation. The wizard shows the same steps, and it cannot look at your device.

## Requirements by target

| Device id | Requirement |
| --- | --- |
| `pi` | Needs 64-bit Linux already installed on your Pi. |
| `computer` | Needs a supported 64-bit Linux installation. |
| `mark1` | Needs 64-bit Debian 13 already installed. |
| `mark2` | Needs 64-bit Debian 13 on its Raspberry Pi 4. |
| `devkit` | Needs 64-bit Debian 13 on its Raspberry Pi 4. |
| `jetson` | Needs supported 64-bit Linux, such as Ubuntu 22.04. |
| `server` | Needs a supported 64-bit Linux installation. |
| `mac` | Apple Silicon and macOS 15 or later are required. Install Homebrew, Bash 4+ and Xcode Command Line Tools first. |
| `windows` | Needs 64-bit Ubuntu in WSL2 with systemd enabled. |
| `other` | Needs a supported 64-bit Linux installation. |

A voice device also needs a microphone, a speaker and an internet connection. On Windows, WSLg must forward the microphone and the speaker.

## Before you install

The wizard shows a separate screen before the install command.

1. Select the system of the OVOS device. Mark I, Mark II, DevKit and Windows have one fixed system. A Mac shows a list of tools in place of the menu.
2. Run the command that the screen shows, on the device.
3. Select the checkbox that says the tools are installed.
4. Select "Show install command".

The wizard keeps this confirmation only in the memory of the page. A change of device or system clears it, and so does a page reload. A setup link does not contain it.

## Supported distributions

All entries need a 64-bit system. The wizard shows the minimum release, but it does not check your release.

| Distribution | Minimum release | Package family |
| --- | --- | --- |
| Debian | 10+ | `debian` |
| Ubuntu | 20.04+ | `debian` |
| Linux Mint | 21+ | `debian` |
| Raspberry Pi OS | 11+ | `debian` |
| Fedora | 37+ | `fedora` |
| Rocky Linux | 8+ | `fedora` |
| AlmaLinux | 8+ | `fedora` |
| CentOS | 8+ | `fedora` |
| Arch Linux | Rolling release | `arch` |
| Manjaro | Rolling release | `arch` |
| EndeavourOS | Rolling release | `arch` |
| CachyOS | Rolling release | `arch` |
| KDE neon | 20.04+ | `debian` |
| Pop!_OS | 22.04+ | `debian` |
| Zorin OS | 16+ | `debian` |
| openSUSE Leap | 15+ | `suse` |
| openSUSE Slowroll | Rolling release | `suse` |
| openSUSE Tumbleweed | Rolling release | `suse` |

The [installer guide](https://github.com/OpenVoiceOS/ovos-installer/blob/main/docs/supported-systems.md) has the current list of the installer. If your system is not in the menu, select "Other / I'm not sure". The wizard then shows `cat /etc/os-release` and does not give an install command.

## Package commands

| Package family | Command |
| --- | --- |
| `debian` | `sudo apt update && sudo apt install curl git sudo bash` |
| `fedora` | `sudo dnf install curl git sudo bash` |
| `arch` | `sudo pacman -Syu --needed curl git sudo bash` |
| `suse` | `sudo zypper refresh && sudo zypper install curl git sudo bash` |

The Arch command also updates the system. On Fedora and related systems, `curl-minimal` can conflict with `curl`. In that case, keep `curl-minimal` and run `sudo dnf install git sudo bash`.

## macOS

Open Terminal without Rosetta. Then do these steps.

1. Run `xcode-select --install`.
2. Install [Homebrew](https://brew.sh/) and finish its "Next steps".
3. Run `brew install bash`.

An Intel Mac is not supported, and the wizard does not give it an install command. See the [Mac guide](https://github.com/OpenVoiceOS/ovos-installer/blob/main/docs/macos.md) of the installer.

## Windows

Use Ubuntu in WSL2. Set `systemd=true` under `[boot]` in `/etc/wsl.conf`. Run all commands in Ubuntu, not in PowerShell.

## Raspberry Pi tuning

The recipe sets `raspberry_pi_tuning: true` for Raspberry Pi, Mark I, Mark II and DevKit. It sets `false` for the other devices. Mark II and DevKit also get `gui: true` and a `hardware` line, and they use the alpha channel.

## Checks on the device

The launcher stops before the installation in these and other cases:

- The system is not 64-bit.
- You run the command as root.
- The system does not agree with the device (Linux, or macOS for a Mac).
- `git` or `sudo` is missing.
- Bash 4 or later is missing.
- The folder `~/ovos-installer` exists.
- `~/.config/ovos-installer`, or a file that the launcher writes there, is a link or has the wrong type.
- A different launcher run holds the lock.

The installer does its own system and hardware checks.

---
[← Prev](recommendations.md) · [Home](index.md) · [Next →](short-codes.md)
