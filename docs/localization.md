# Languages

<!-- agent-hint
covers: the wizard languages, example sentences per language, how translation catalogs work and how to change them
source: dist/scenario.mjs, dist/i18n.mjs, dist/locales/, dist/starter-examples.mjs, server/relay/server/launch-errors.mjs
generated: no
verify: python3 docs/check_examples.py
see: docs/development.md
-->

This page lists the languages of the wizard and tells you how to maintain its translations. One choice sets the language of the wizard and of the assistant.

## Wizard languages

"Sentences" is the number of example sentences on the page after installation. A language without a wizard entry starts in a language of the same family, or in English.

| Code | Name | Sentences | Time question |
| --- | --- | --- | --- |
| `pt-pt` | Português | 4 | Que horas são? |
| `pt-br` | not supported | 0 | |
| `es-co` | not supported | 0 | |
| `fr-fr` | Français | 4 | Quelle heure est-il ? |
| `it-it` | Italiano | 4 | Che ore sono? |
| `de-de` | Deutsch | 4 | Wie spät ist es? |
| `nl-nl` | Nederlands | 4 | Hoe laat is het? |
| `da-dk` | not supported | 0 | |
| `kab-dz` | Taqbaylit | 0 | |
| `hi-in` | हिन्दी | 0 | |
| `bn-in` | not supported | 0 | |
| `mwr` | not supported | 0 | |
| `ca-es` | Català | 4 | Quina hora és? |
| `en-us` | English (US) | 4 | What time is it? |
| `es-es` | Español | 4 | ¿Qué hora es? |
| `eu-es` | Euskara | 3 | Zer ordu da? |
| `gl-es` | Galego | 4 | Que hora é? |

A browser set to `pt-BR` gets `pt-pt`, and a browser set to `es-CO` gets `es-es`. Hindi and Kabyle cannot use local speech, and they show no example sentences.

## What is translated

The catalogs translate the wizard text. They do not translate commands, YAML, URLs, language names or the greeting sentence. The launcher has its own terminal messages. The installer can print English text.

The page loads only the catalog of the selected language. A failed load shows a message, and you can try again.

## Change a catalog

The catalogs are in `dist/locales/<code>.json`. Each key is the English source text, and each value is the translation.

1. Add the same key to every catalog, `en-us.json` included.
2. Keep every `{name}` placeholder.
3. Keep the `<em>` tags of a heading. Other markup is not permitted.
4. Run `npm test`.

A key can be a whole sentence or a longer paragraph. A whole entry has priority over its sentences. A key with a placeholder matches the longest literal template first.

Read the screen that uses a text before you translate it. The words "Use", "Skills" and "shell" have more than one meaning. "Use" is a noun on the review screen. A skill is a function of the assistant. The "shell" of a printed satellite is its case.

## Add a language

Change these places:

1. `LANGUAGES` in [scenario.mjs](../dist/scenario.mjs).
2. `UI_LOCALES` in [i18n.mjs](../dist/i18n.mjs) and a catalog in `dist/locales/`.
3. The `locale` values of `COMPACT_FIELDS` in both copies of `recipe-code.mjs` (`dist/` and `server/relay/vendor/`). Add the value at the end of the list.
4. `localeFlag` in [recommendations.mjs](../dist/recommendations.mjs), and the flag of the region in `dist/assets/flags/` if it is not there.
5. `LAUNCH_ERRORS` in [launch-errors.mjs](../server/relay/server/launch-errors.mjs).
6. The decoder and the messages in [ovos-start-launcher](https://github.com/OpenVoiceOS/ovos-start-launcher).

## Trivia

The wizard shows short project facts, each with a source link. They are in `PROJECT_FACTS` in [facts.mjs](../dist/facts.mjs). Keep people, dates and links exact in a translation.

---
[← Prev](post-install.md) · [Home](index.md) · [Next →](self-hosting.md)
