# HTTP API

<!-- agent-hint
covers: endpoints, authentication, response codes, installer events, Home Assistant handoff, limits, expiry
source: server/node-api.mjs, server/node-server.mjs, server/relay/server/worker.mjs, server/home-assistant.mjs, server/relay/server/launch.mjs
generated: no
verify: python3 docs/check_examples.py
see: docs/self-hosting.md
-->

This page is the reference of the progress API. Read it to change the wizard, the launcher or the server.

## Endpoints

| Path | Method | Caller | Use |
| --- | --- | --- | --- |
| `/healthz` | GET | monitoring | Answers `{"ok":true}` when SQLite answers |
| `/api/install` | POST, OPTIONS | wizard | `{"code": …}` creates or restores a record, `{"id": …}` reads its status |
| `/api/connections` | POST, OPTIONS | wizard | Saves or removes Home Assistant data for a waiting record |
| `/s/<capability>` | GET | device | Returns the bootstrap shell script |
| `/v1/events` | POST | device | Records one installer event |
| `/v1/homeassistant` | POST | device | Returns the saved Home Assistant data one time |

The API answers 404 for a path that it does not have, a wrong method or a URL with a query. A wizard request from an origin that is not allowed gets 403. The paths `/v1/sessions` and `/v1/session` are internal and are not reachable.

## Authentication

The wizard sends a random 32-byte credential as `Authorization: Bearer <64 hex characters>`. It sends no cookies. A wizard request must come from an allowed origin. The server derives the owner of a record from the credential. A different browser cannot read the record.

The server creates two capabilities for each record. The launch capability has 22 characters and gets the bootstrap. The device token has 64 hexadecimal characters. It sends events and gets the Home Assistant data. It cannot read status. The database holds only hashes of the two.

## Status fields

A response for a record has `id`, `status`, `attention`, `phase`, `progressRank`, `audioStatus`, `microphoneStatus`, `completedSteps`, `createdAt`, `startedAt`, `installedAt`, `updatedAt`, `expiresAt`, `estimate`, `homeassistantReady` and `homeassistantClaimed`. A failed record can have `errorUrl`. A response to a `code` request also has `launchToken`.

## Events

The device sends `{"event": "<name>"}` to `/v1/events`. A `failed` event can also have `errorUrl`. The API answers `{"accepted": true}` or `{"accepted": false}`.

| Event | Accepted |
| --- | --- |
| `started` | While no later milestone is recorded |
| `downloading` | While no later milestone is recorded |
| `installing` | While no later milestone is recorded |
| `installed` | While no later milestone is recorded |
| `services_ready` | After `installed` |
| `voice_ready` | After `installed` |
| `stage_system` | Until `installed`, and not below the recorded phase |
| `stage_packages` | Until `installed`, and not below the recorded phase |
| `stage_services` | Until `installed`, and not below the recorded phase |
| `stage_finalize` | Until `installed`, and not below the recorded phase |
| `packages_installed` | From `installing` |
| `audio_configured` | From `installing` |
| `components_installed` | From `installing` |
| `audio_checking` | After `installed` |
| `audio_passed` | After `installed` |
| `audio_failed` | After `installed` |
| `microphone_checking` | After `installed` |
| `microphone_passed` | After `installed` |
| `microphone_failed` | After `installed` |
| `needs_attention` | After `installed` |
| `failed` | Before `installed` |
| `cancelled` | Before `installed` |

No event is accepted after `failed` or `cancelled`. A `passed` check needs a `checking` event first, or an earlier pass. `audio_checking` resets the microphone result. `voice_ready` sets both results to passed. `completedSteps` adds `services_started` from the `services_ready` event.

## Home Assistant handoff

The wizard sends `{"id": …, "homeassistant": {"url": …, "token": …}}`, or `null` in place of the object to remove it. The server encrypts the data with AES-256-GCM and binds it to the record and the recipe. It never connects to Home Assistant. HTTPS protects the data in transit, and the encryption protects it at rest. This is not end-to-end encryption.

The device gets two text lines: the address and the token. The server erases the data at once. A second request gets 410. A record without saved data gets 204, and the launcher then asks in the terminal. The data expires with the one-hour limit of the command. The server removes expired data on each request and once a minute.

## Response codes

| Code | Meaning |
| --- | --- |
| 200 | Success. `/s/` also answers 200 for its error scripts |
| 204 | Preflight accepted, or no Home Assistant data |
| 400 | Invalid payload or setup code |
| 401 | Missing or unknown bearer token |
| 403 | Origin or preflight not allowed |
| 404 | Unknown path or method, or a URL with a query |
| 409 | The installation started, the recipe has no Home Assistant, or a write conflict |
| 410 | Record, command or data expired |
| 413 | Request body over the limit |
| 429 | Rate or record limit |
| 503 | Service error |

## Limits

| Limit | Value |
| --- | --- |
| Lifetime of a setup code | 3600 seconds |
| Lifetime of a record | 86400 seconds |
| Requests in one minute, for each client address | 180 |
| Requests in one minute, total | 1200 |
| Records created in one minute, for each client address | 10 |
| Records created in one minute, total | 60 |
| Records for each owner | 20 |
| Records in the database | 2000 |
| Accepted events that change a record | 120 |
| Request body | 1024 bytes |
| Request body of `/api/connections` | 6144 bytes |

A device that did not start before the code expires cannot send events. The server deletes expired records when it creates records.

---
[← Prev](self-hosting.md) · [Home](index.md) · [Next →](development.md)
