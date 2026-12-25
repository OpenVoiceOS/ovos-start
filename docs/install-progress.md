# Installation progress and recovery

<!-- agent-hint
covers: status values, checkpoints, receipts, polling, time estimates, failure report and retry
source: dist/install-progress.mjs, dist/post-install.mjs, server/relay/server/worker.mjs, server/relay/server/timing.mjs, dist/report-link.mjs
generated: no
verify: python3 docs/check_examples.py
see: docs/api.md
-->

This page tells you what the wizard shows while the device installs. Read it when the page and the terminal do not agree.

The wizard shows only events that the device reports. A copy of the command is not proof of an installation. The terminal on the device has the full messages.

## Status values

| Status | Page heading |
| --- | --- |
| `waiting` | Waiting for your device |
| `started` | Installing OVOS |
| `downloading` | Installing OVOS |
| `installing` | Installing OVOS |
| `installed` | OVOS is installed |
| `services_ready` | OVOS is installed |
| `voice_ready` | OVOS is ready! |
| `failed` | Installation stopped |
| `cancelled` | Installation cancelled |

A status does not go back. `failed` and `cancelled` are final, and they can only occur before `installed`. `installed` means that the installer ended with success. It does not prove that audio works. When both audio results are "Passed", the heading of a voice device is "OVOS is ready!". A server keeps "OVOS is installed".

## Checkpoints

| Checkpoint | Receipts under it |
| --- | --- |
| Download installer | none |
| Prepare your device | Audio configured |
| Install OVOS | System packages installed, OVOS components installed |
| Set up services | Services started |
| Finish installation | none |

The installer phase moves the current checkpoint. A receipt appears only when the device reports that the task finished. A launcher that reports no phase leaves the later checkpoints unconfirmed.

## Freshness and time

While the installation runs, the page shows the age of the last device event. A successful poll does not reset it. After two minutes without an event, the page tells you to look at the terminal.

The page also shows the elapsed time. It shows a time range only if the same browser has five or more completed installations of the same kind in unexpired records. "Same kind" means the same device, Pi model, RAM, processor, method, speech, purpose, skills and language. Without them, it says that the time varies.

## Password prompt

The installer can ask for your password in the terminal. You do not see the characters that you type. On Windows, use your Ubuntu password.

## Failure and retry

For a failed run, the page shows the last confirmed checkpoint and a link to Matrix chat. The launcher tells the installer to upload a filtered report of the current run to `paste.uoi.io`, without a question in the terminal. If the upload succeeds, the page shows the link and a "Copy link" button. The filter removes known secret values and common credential fields. It does not make the report anonymous. See the [installer automation guide](https://github.com/OpenVoiceOS/ovos-installer/blob/main/docs/automation.md#environment-variables).

The wizard accepts only a direct `https://paste.uoi.io/<id>` link and does not read the report.

After a failure or a cancel, you can copy a retry command. It has a fresh code and the same choices. It does not resume the old run. You must paste it yourself.

## Connection and lifetime

The page asks the API for status every 5 seconds. After a confirmed voice check, it asks every 30 seconds. After an error, it asks every 15 seconds and shows a "Reconnecting" badge. It stops after a failed or cancelled run and at the end of the record.

A record lives for 24 hours from its creation. After that, the page tells you that updates ended, and you can still run the device check. A page reload restores the same record if the browser permits storage, because the browser keeps its credential there.

The install has no dependency on the page. If the connection fails, the installation on the device continues.

---
[← Prev](short-codes.md) · [Home](index.md) · [Next →](post-install.md)
