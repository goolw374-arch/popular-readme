[中文](SKILL.md) | English

# popular-readme

A top-starred repository's README is the **project homepage**, not the full manual. The first 10 seconds must answer: what is this, why should I care, and how do I try it now. Keep only what helps readers choose their next step; link out for the rest.

## Workflow

1. **Gather facts first**: read the existing README, docs, `package.json` / `pyproject.toml` / `Cargo.toml`, scripts, and examples to confirm install commands, runtime requirements, sample output, screenshots, license, and project status. Run commands when possible; if material is missing, leave `[TODO: ...]` or ask the user — **never invent** stars, numbers, users, or selling points. When rewriting, keep facts, links, license, and acknowledgements that are still true; do not overwrite the only copy without consent.
2. **Write the first screen** (first 25–40 lines): project name → one-sentence positioning (what + who + what it solves) → visual evidence (real screenshots/GIF for apps) → 0–4 informative badges + one row of main links → the fastest working path.
3. **Pick a skeleton by type**: library/framework/SDK (positioning → 3 concrete features → install/minimal example → docs); app/self-hosted/CLI (screenshot → capabilities → install → first use → docs); list/learning resources (value → how to use/contents → items → contributing); opinionated/agent skills (stance → 30-second install → workflow → reference); mature infrastructure (identity → user/developer entry points → governance/community). Copy ready-to-fill skeletons from `references/templates.en.md`.
4. **Write the body**:
   - 3–6 features, **bold label + concrete mechanism, number, or scenario**; no "powerful, elegant".
   - Installation gives the fastest working path first: prerequisites + one command + expected result; separate shells/platforms; other methods get links only.
   - Give a minimal runnable example with real output; cover only the minimum required configuration.
   - Docs/community/contributing/license get entry points and 3–5 links only; license at the end; sponsors late; security issues go through private disclosure.
   - Preview status, EOL, breaking changes, security and telemetry notes go near the first screen (`> [!IMPORTANT]`, etc.).

## Three hard rules

- **Say what it can do — and what it cannot do**: after the capabilities, add 2–4 points on what it does not do, who it is not for (`Not for you if…`), what it requires (OS, hardware, account, network), and known limits and trade-offs. Mark planned work as planned; never present it as available. Keep only real limits that affect a decision; no legal disclaimer essays or fake humility.
- **Talk like a person, don't scare readers away**: talk to a smart developer you just met — friendly, equal, direct. Use everyday words instead of jargon; when a term is unavoidable, explain it in one plain sentence first. Remove marketing speak, condescension (`simply` / `just` / `obviously`), empty superlatives, and putting competitors down. Active, short, one consistent personality throughout.
- **Keep these out of the README**: detailed technical principles, long architecture essays, algorithm derivations, source walkthroughs, complex jargon and internal slang, the full API/config/CLI reference, changelog, team/hiring/long ads/long vision statements, the full license text, detailed contribution rules, unverified comparisons and marketing slogans. Give one line plus a link to dedicated docs. **Test: does the reader need this line when deciding whether to use it and how to start?**

## Links and bilingual sync

- **Link generously, precisely, and clickably**: give every "want to know more" hook a descriptive contextual link; point badges at useful pages; add a quick nav row at the top; end with a "Learn more" index (icon + bold linked title + one sentence about what is inside). Link to the most precise subpage or anchor (e.g. `CONTRIBUTING.md#checklist`); never write "click here" or "details".
- **Create and update the English version in sync (mandatory)**: when the user writes in Chinese or the repository has a Chinese README, deliver Chinese `README.md` + English `README.en.md` together by default (follow the repo's existing naming). Both files need a language switch at the top pointing at each other. Change one, change the other in the same round: heading levels, code-block content, version numbers, figures, limits, license, and link positions align. English is a rewrite, not literal machine translation; keep commands, package names, URLs, and code identifiers unchanged. Omit the other language only when the user explicitly asks for a single language.
- **Format**: short — if 100 lines explain it, do not write 300; one H1, body starts at H2 without skipping levels; label code blocks with their language; 0–4 badges; table of contents only for long READMEs; do not copy other people's sentences or images.

## Self-check and delivery

- Run `python <skill-base>/scripts/readme_audit.py path/to/README.md`: checks code fences, relative links/images, placeholders, badge count, empty hype words and condescending wording, capability boundaries, and link count; auto-pairs `README.en.md` to compare heading levels, code-block content, and language-switch links. **Exit code 0 only means no hard defects, not that the README is good**; judge content quality with `references/checklist.en.md`.
- When `humanizer-zh` (Chinese) or `humanizer` (English) is installed, load those skills by name before delivery and give each language draft its pass: change expression only, leave facts, commands, numbers, limits, and links untouched. Skip if not installed.
- On delivery, give the README path(s) — both when bilingual — what the user still needs to provide (screenshots/real output/benchmark sources/versions/license), which commands were verified, and which were not.

## References (read on demand)

- `references/templates.en.md` — five archetype skeletons with limits sections, contextual links, and a "Learn more" index.
- `references/patterns.en.md` — 16 real READMEs broken down: excerpt / why it works / how to imitate.
- `references/checklist.en.md` — pre-delivery checklist (facts, first screen, boundaries, voice, links, bilingual sync).
- `references/research.en.md` — statistics, method, limitations, and sources for the 49 starred samples.
- `scripts/readme_audit.py` — mechanical audit script, standard library only.

This skill's docs are maintained in Chinese/English pairs: `SKILL.md` ↔ `SKILL.en.md`, `references/*.md` ↔ `references/*.en.md`. When a rule, number, or link changes in one file, update its counterpart in the same round and run the audit script.
