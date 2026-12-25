# After the installation

<!-- agent-hint
covers: speaker and microphone checks, the recovery check command, example questions, next steps, running the wizard again
source: dist/post-install.mjs, dist/post-install-content.mjs, dist/install-progress.mjs, dist/starter-examples.mjs
generated: no
verify: python3 docs/check_examples.py
see: docs/localization.md
-->

This page tells you what the wizard shows after a successful installation.

## Speaker and microphone checks

The launcher asks the questions in the terminal. The page shows the two results.

| Result | Passed means |
| --- | --- |
| Speaker | You confirmed that you heard the test sound |
| Microphone & voice | You confirmed a correct spoken reply from OVOS |

Each result is "Not checked", "Checking", "Passed" or "Failed". While the page has no connection, a check that runs shows "Awaiting result". A check that you defer stays "Not checked". A failed check does not change the installation to failed. When both results are "Passed", the page shows "OVOS is ready!".

A server has no local audio checks. The page tells you how to connect the first satellite.

## Run the check again

The launcher keeps a check script on the device. It also works after a restart. The browser never runs it.

```bash
sh "$HOME/.config/ovos-installer/check-setup.sh"
```

The script checks the services. On a voice device, it also asks the audio questions again.

## First questions

The panel "Try asking" shows example sentences for the assistant language. It tells you to say "Hey Mycroft", or your own wake word, and to wait for the listening sound. Before the audio check passes, the panel is closed.

The sentences come from the intent files of the date and time, alerts and weather skills. [starter-examples.mjs](../dist/starter-examples.mjs) records the source line of each sentence. Weather needs an internet connection and a configured location. The page shows no examples for a setup without standard skills, for a server, or for a language without source sentences. See the [language table](localization.md#wizard-languages).

## Next steps

| Card | Shown when | Link |
| --- | --- | --- |
| Skills | Always | `https://andlo.github.io/ovos-klondike-mercantile/` |
| Home Assistant | You added Home Assistant | `https://openvoiceos.github.io/beta-technical-manual/home-assistant/` |
| AI | You added AI conversations | `https://openvoiceos.github.io/beta-technical-manual/openai-plugin/` |
| Satellite | The setup is a server | `https://openvoiceos.github.io/beta-technical-manual/satellites/` |
| Help | Always | `https://matrix.to/#/#openvoiceos:matrix.org` |

The satellite link is not a card. It is in the panel "Connect your first satellite", above the cards.

The page also links two short videos on YouTube. They have Dutch audio and use extra integrations. The page loads no YouTube content until you open a link.

## Run the wizard again

The button at the end keeps your choices and starts at the language question. It makes a fresh code, asks again for the tool confirmation and sets the statistics switch on. The old record stays. It does not copy or run anything.

---
[← Prev](install-progress.md) · [Home](index.md) · [Next →](localization.md)
