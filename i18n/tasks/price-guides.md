# Task: two new guides and a sourced integrator price (25 Nov 2026)

You translate one language end to end. Work from `D:\Claude\kai-landing`.

## What changed in English

1. New guide `guides/kommo-crm-pricing`: Kommo plans and prices, amoCRM prices in rubles, setup cost.
2. New guide `guides/connect-pipedrive-to-chatgpt-copilot-claude`: ways to connect Pipedrive to AI assistants.
3. Three older guides (amocrm-pipeline-setup, ai-assistant-for-amocrm, kommo-ai-tools-compared): the integrator price
   line now carries price marks and a source note.

## Your files

- Read first: `i18n/pages/README-translators.md` (all hard rules, including the new rule 7 about `{{px:…}}` marks).
- To translate: `i18n/pages/todo-<lang>-guides-a.json` (10 strings) and `i18n/pages/todo-<lang>-guides-b.json`
  (172 strings). Format: `{"<page>": ["English string", ...]}`, in page order.
- To write: add every string to the existing dictionary of the same chunk, `i18n/pages/<lang>-guides-a.json` and
  `i18n/pages/<lang>-guides-b.json` (`{"lang": …, "strings": {English: translation}}`). Insert new entries before the
  final closing braces with Edit, in several parts; the file must stay valid JSON after every step. Never drop or
  change keys that are already there. Old versions of the changed strings are in the file: reuse their wording.

## Rules specific to this task

- Price marks `{{px:…}}`: see README rule 7. Example: `≈ ${{px:integ_usd}} or €{{px:integ_eur}}` →
  German `≈ ${{px:integ_usd}} oder €{{px:integ_eur}}`. The marks are the same, only the words change.
- Not translated, left exactly as in English: Kommo plan names Base, Advanced, Pro, Enterprise (also inside sentences);
  Kai plan names Start, Pro, Max; ChatGPT, Claude, Copilot, Microsoft Copilot Studio, Pipedrive, Pipedrive MCP, MCP,
  OAuth, QSOFT, PayPal, SSO, SLA, vc.ru, Microsoft Learn; everything inside `<code>` and `<kbd>` (interface labels of
  ChatGPT and Claude stay English); the names of documents inside links in the two "Sources" lists when they are
  English titles (`Pipedrive MCP server`, `Pipedrive launches native MCP server`).
- amoCRM plan cells `Basic (Базовый)`, `Advanced (Расширенный)`, `Professional (Профессиональный)`: translate the
  English word if your language has a natural one, keep the Russian name in brackets as it is (it is the name on the
  amoCRM site).
- Currency words: "rubles", "US dollars", "euros", "tenge", "soums" in your language's usual form; `RUB` may become the
  usual abbreviation or word in your language, `₽` stays.
- `<title>` strings (they end with ` | Kai`): the translation is at most 70 characters including ` | Kai`.
  Meta descriptions (the long strings that start with "Kommo plans in 2026:" and "Four ways to connect Pipedrive to
  AI:"): the translation is 70 to 158 characters. Count them. Shorten the wording, never the facts.
- Titles, headings and "keywords" strings are SEO text: write them the way people in your language type the query.
  Keywords: 6 to 10 items, brand names kept.
- Tone as in the rest of your dictionary (informal "you" where the dictionary uses it).

## Check, then stop

```
PYTHONUTF8=1 py -3.12 i18n_pages.py check <lang> src-guides-a src-guides-b
```

Must print `missing 0, rejected 0`. A rejected key means the tags, the digits or the price marks differ from English:
fix it and run again. Then delete your two `todo-<lang>-guides-*.json` files.

Do not touch any other file, do not run git, do not build pages. Keep helper scripts only in your own scratchpad
folder. Your final message: the check line for your language, the character counts of the two titles and the two
descriptions, and anything in the English source that looked wrong or untranslatable.
