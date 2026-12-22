[中文](SKILL.md) | English

# Popular README

A top-starred repository's README is the **project's homepage**, not the full manual. In the first 10 seconds, a reader (especially a developer) decides three things: what is this, why should I care, and how do I try it right now. Keep only what helps the reader choose the next step; link everything else.

This skill distills the common patterns of 49 READMEs from highly starred repositories (sample, method, and limitations in `references/research.en.md`):

- Median length is about 170 lines; 55% are under 200 lines. Long ones are resource lists, tutorials, or full manuals, not typical tools.
- Top badges are optional: about 37% put badges near the top; most others use none or only one or two.
- 65% include code blocks, usually early: the command that makes the project work appears before the reader has to scroll far.
- Only about 20% use a table of contents; reserve it for READMEs over 300 lines or with many sections.

## Step 1: Gather facts before writing

Before writing a single sentence, get facts from the repository and the user. **If something cannot be verified, leave `[TODO: ...]` or ask; never invent it.**

1. **Positioning**: read the existing README, docs, homepage, and repository description. Extract the name, one-sentence positioning, target audience, problem solved, and the biggest difference from alternatives.
2. **Install and run**: read `package.json`, `pyproject.toml`, `Cargo.toml`, `go.mod`, `Makefile`, `bin`, `scripts`, CI config, and examples. Confirm the real entry command, runtime version, and supported platforms. **Run it when possible** (at least `--help` or the tests). Mark unverified commands as unverified.
3. **Showable evidence**: screenshots/GIFs or sample output in `docs/`, `assets/`, and `examples/`; real benchmarks (with source and date); integrations, models, or platforms; real users or case studies. If there is none, say so; do not fabricate.
4. **Legal and status**: license type, current stage (alpha/beta/preview/stable/EOL/deprecated), security notes, telemetry.
5. **When rewriting**: keep facts, links, license, and acknowledgements that are still true; remove stale content, bragging, and jargon walls that scare readers away. Unless the user explicitly agrees, write a new file or diff instead of overwriting the only copy. If the repository already has an English version (e.g. `README.en.md`), it is part of the source material and must be updated in sync per Step 7.

Keep a short internal cheat sheet (not for the README): one-sentence positioning, the three hardest facts, the shortest path to success.

## Step 2: The first screen (first 25–40 lines) decides whether readers stay

Use this order; omit anything you lack evidence for rather than filling it with fluff:

| Order | What to put | Requirement |
| --- | --- | --- |
| 1 | Project name | `# Name`, or a hero image / benefit-led headline. Apps may start with a logo or banner |
| 2 | One-sentence positioning | Noun + category + use, or verb + scenario + benefit. Specific and checkable |
| 3 | Visual evidence | Screenshot or GIF for apps/CLIs; logo or a minimal code example for libraries. A UI without an image is a big loss |
| 4 | Badges and main links | 0–4 informative badges (license, version, CI, downloads); one row of Docs · Quick start · Website · Discord |
| 5 | Fastest working path | Near the top: the install command + prerequisites + what happens after running it. Even a minimal example counts |

Three highly starred ways to write the positioning line (learn the structure, not the sentence):

- **React**: "React is a JavaScript library for building user interfaces." — noun + category + purpose, one sentence.
- **MarkItDown**: "MarkItDown is a lightweight Python utility for converting various files to Markdown for use with LLMs…" — noun + qualifier + specific job, followed by a comparison with similar tools.
- **Ollama**: "Start building with open models. Access the latest releases locally or in the cloud with complete privacy." — verb-first + scenario + benefit.

Read it back: can a developer who has never heard of the project tell from the first screen alone whether to keep going?

## Step 3: Choose the right archetype

Do not write every README the same way. Identify the project type first, then pick a skeleton (full templates in `references/templates.en.md`):

| Archetype | Typical projects | What the reader wants | Body focus | Reference length |
| --- | --- | --- | --- | --- |
| **Library / framework / SDK** | React, Transformers, shadcn/ui | Decide if it fits, how to install, a minimal example | Positioning → 3 core traits or task entry points → install/minimal example → docs/community/contributing/license | 80–200 lines, can be shorter |
| **App / self-hosted / CLI** | Open WebUI, n8n, Ollama, Excalidraw, MarkItDown | See it working, know whether it runs on their machine | Screenshot/GIF → core capabilities → install (per platform) → first use → docs/community/contributing/license | 150–400 lines |
| **List / learning resources / Awesome** | build-your-own-x, free-programming-books, developer-roadmap, HelloGitHub | How to use the list and where the content is | Value sentence → how to use / contents → the items themselves (categorized lists/tables, searchable) → contributing/translations/license | Driven by content; can be long |
| **Opinionated / agent skills / methodology** | mattpocock/skills, superpowers, ECC | Why you built it, why trust it, how to use it in 30 seconds | Stance and problem → install (collapsed per agent/platform) → workflow/what's inside → reference/community/license | 150–400 lines |
| **Mature infrastructure / large platform** | Kubernetes, Go, VS Code, Linux | Where do I start? | One-line identity → user entry, developer entry, governance/community/contributing links | 50–200 lines; details live on the website and docs site |

When a project spans two types, follow what the reader needs to do next. For a developer tool with a UI, for example, the screenshot and install command come before architecture notes.

## Step 4: How to write each section

### Features / capabilities

- 3–6 bullets, **bold label + concrete result**. Use numbers, platforms, commands, or shortcuts when you have them. Excalidraw's style: "**Arrows that follow your shapes**: arrow binding, labeled arrows and elbow arrows."
- Describe what the user gets, not how impressive the implementation is; delete restatements. "Powerful, elegant, high-performance" is not a feature.
- Task-oriented subheadings beat piles of nouns. Transformers uses `Try a model` / `Run inference` / `Serve models` / `Train models`, so readers enter by task.
- Short lists beat long paragraphs; use tables only for real comparisons, platform matrices, or list entries.

### Installation / Quick start

- **Fastest working path first**: one command + prerequisites (runtime version, OS, Docker, GPU) + the expected result (n8n: "Access the editor at http://localhost:5678").
- Label code blocks with their language; separate shells/platforms (bash and PowerShell do not go in one block); comments carry only necessary information.
- Show the most common path first, then link to Docker, building from source, manual install, and other docs. Do not flatten seven or eight methods at the top.
- Do not invent choices when there is only one; for multiple agents/platforms, collapse each command with `<details>` (as mattpocock/skills does).
- Commands must be copy-paste runnable: no custom prompt characters, no placeholders mixed in. Mark values the user must replace with obvious `<your-...>` and explain them.

### Usage / examples

- Give a copy-paste minimal example showing input → output (or a screenshot); output must be real.
- When an API key, config file, or data directory is required, cover only the minimum necessary variables and where they go; link to the docs for the rest.
- One sentence before and after each code block: what it does, what the reader should see, and where to go next.

### Docs / community / contributing / license

- **Docs**: the README does not duplicate the full documentation. React, Next.js, and shadcn/ui keep READMEs short, leaving learning paths and API references on the docs site; link the entry points and a few most-used pages.
- **Community**: Discord, Discussions, forums, issue templates — list only public, joinable, active channels, one per line.
- **Contributing**: link CONTRIBUTING.md / good first issues / guidelines / discussions in a sentence or two of welcome; do not move the whole process into the README.
- **Security**: report vulnerabilities privately per SECURITY.md; do not direct readers to a public issue.
- **License**: name the license at the end and link LICENSE; if a badge already states it at the top, no long paragraph is needed.
- **Sponsors**: a separate section, placed late, never blocking install or docs. Label sponsored content.

### Status and honesty

- Developer preview, beta, EOL, deprecation, breaking changes, security notes, and telemetry on by default belong near the first screen, using GitHub's `> [!NOTE]` / `> [!IMPORTANT]` / `> [!WARNING]`. See DeepSeek Harness's "Developer preview" warning, Vue 2's EOL notice, MarkItDown's I/O security note, and OpenClaw's explicit telemetry paragraph.
- Never invent stars, downloads, benchmarks, or "used by X". Cite the source and date for numbers so readers can verify them.

## Step 5: Say what it can do — and what it cannot do

Readers do not just want to know what you can do; they want to know whether they are wasting their time. A README that lists only strengths sets wrong expectations, then loses people at the first limitation. **Stating the boundaries plainly makes the project more credible.**

### Capabilities and boundaries come in pairs

- After the capability list and before installation (or right next to "why / what you get"), add 2–4 points that state:
  - **What it does not do / is not**: explicit non-goals ("not a general-purpose X", "does not replace Y", "no hosted service").
  - **Who it is not for**: `Not for you if…`. Help readers rule themselves out.
  - **What it requires**: OS/runtime versions, hardware (GPU/VRAM), accounts, network access, Docker, etc. Use concrete numbers when you have them.
  - **Known limitations and trade-offs**: experimental or unsupported features, performance boundaries, whether data stays local or goes to the cloud, pricing, open-source scope. Mark planned capabilities as "planned / not yet supported"; never present them as available.
- Keep only real limitations that affect a reader's decision. No legal disclaimers, no fake humility.
- Put limits near the front, not as the last FAQ entry. Examples: MarkItDown says "NOTE: Image captioning and speech transcription rely on web-hosted services."; ComfyUI explains its core works fully offline while optional paid API nodes must be enabled explicitly; mattpocock/skills warns to install for one agent only, because "installing both gives you every skill twice".
- Keep these boundaries in both the Chinese and English versions, never only one.

### What NOT to put in the README

The README is the front page, not a paper, a manual, or a junk drawer. Even if the following is true and important, **do not expand on it here** — give one line and a link:

- **Detailed technical principles**: long architecture essays, algorithm derivations, implementation details, protocol/kernel design, source-code walkthroughs → `docs/architecture.md`, design docs, or a blog. In the README at most one sentence on "why it is designed this way" plus a link.
- **Complex jargon and internal slang**: acronyms, internal codenames, academic terms, industry buzzwords. Use plain words whenever possible; if a term is unavoidable, explain it in one human sentence at first mention (what it is, why the reader should care). If a concept cannot be explained in one plain sentence, it does not belong in the README.
- **The full API / configuration / CLI reference**: every argument, option, and exit code → docs site or `docs/`; the README keeps a minimal example and the 3–5 most-used entry points.
- **Changelog and version history** → CHANGELOG / Releases.
- **Team lists, hiring, long sponsor ads, long vision statements, irrelevant security/compliance detail** → dedicated docs or links.
- **The full license text and detailed contribution process** → LICENSE / CONTRIBUTING.
- **Unverified performance comparisons, marketing slogans, numbers nobody can reproduce** → delete, or add a source and date.

Test: **does the reader need this line at the moment they decide "should I use this, and how do I start?"** If not, link out.

## Step 6: Voice and format

### Voice: talk like a person, don't scare readers away

- **Talk to a smart developer you just met**: friendly, direct, equal. Do not talk down, lecture, or show off jargon. Someone hearing about the project for the first time should still understand the first screen and install steps.
- **Use everyday words**: "turn PDFs into text" beats "implement multimodal document structured representation". When a term is unavoidable, first explain in one plain sentence what problem it solves.
- **Avoid words that imply "this is easy"**: `simply`, `just`, `obviously`, `of course`, "even a beginner can" make anyone who is stuck feel stupid. Write the steps directly instead.
- **No marketing, no putting competitors down**: drop "revolutionary, ultimate, world-leading, game-changing"; use facts, numbers, and concrete scenarios. No "the best X, period", and no mocking other projects or users.
- **Confident but not exaggerated**: state capabilities and boundaries; do not promise what the project cannot do; no empty "make the world a better place".
- **Active, short, "you"**: short sentences, active voice, verbs first. English should sound like an English project's own README, not translated prose; Chinese should read like natural Chinese, not word-for-word English.
- **One consistent personality**: formal docs or a casual personal project are both fine, but do not open like an ad, continue like a paper, and end like a disclaimer. Opinionated projects can take a stance; keep the facts objective.
- **Read-aloud test**: read the first screen, installation, and limitations sections to a smart person unfamiliar with the project. If they ask "so what does it actually do?", it is not done yet.

### Links: let readers jump straight to what they want

**Whenever a phrase makes readers want to know more, link it to the matching doc, subpage, or anchor.** Be generous with links — see the HTML Concept Labs README: about 67 lines, 24 non-badge links, and 18 distinct targets — as long as every link goes where the reader actually wants to go and the link text itself says what they will find there.

- **Link every "want to read more" hook in the prose**: after the positioning sentence, capability bullets, and usage notes, add contextual links such as `[→ Why we built this: four "no-picture" puzzles and three beliefs](docs/en/about.md)` or `[→ Read the full vision](docs/en/vision.md)`. Let the link text carry the purpose or an arrow; never use "click here" or "details" as link text.
- **Make badges double as shortcuts**: point each badge at a useful page: `Live demo` → online demo, `PRs Welcome` → CONTRIBUTING.md, `Any Field` → wishlist, `Single File` → CONTRIBUTING.md#checklist, `License` → LICENSE. A badge is a navigation button, not decoration.
- **Add a quick nav row at the top**: e.g. `Live demo · Vision · How to use · More`; long READMEs also get a table of contents with anchors. Readers pick their destination first, then read.
- **End with a "Learn more / More" index**: one line per item — icon + bold linked title + one sentence on what it contains — covering the independent docs: about, vision, layout/structure, contributing, wishlist, FAQ, license, contributors, and so on. The HTML Concept Labs README's `## 更多内容` ("More") section lists eight items: what this is, full vision, current collection and repo layout, contributing, concept wishlist, FAQ, license, and contributors/thanks.
- **Link to the most precise location**: when a subpage or anchor exists, do not drop readers on the repo homepage; use `CONTRIBUTING.md#checklist`, `CONTRIBUTING.md#credits`, `docs/en/faq.md`. Use relative links inside the repo, and make link text describe the destination ("Current collection and repo layout", "FAQ"), not "here" or "more".
- **Every link must be real, clickable, and worth clicking**: no empty pages, placeholder URLs, or stale addresses; do not repeat the same link several times in one screen; do not turn the prose into a link dump for density — a contextual link at the end of a paragraph or on a key phrase is enough.
- **Keep one shared "link map" across languages**: a link in each language points to the matching language document; positions, counts, and structure match as closely as possible; whenever you add or remove a link, check both sides in sync.

### Format

- **Short**: if 100 lines can explain it, do not write 300. Add a table of contents and anchors for long documents; not for short ones. Keep TOC top-level rather than mirroring every heading.
- **Structure**: one H1; body starts at H2 without skipping levels. Put a space between Chinese and English text; keep terminology, casing, and punctuation consistent.
- **Visuals**: 0–4 badges that carry information and are clickable; no decorative "PRs welcome / made with love" walls. Emoji can lead feature bullets, but sparingly; do not hang one on every heading. Images need alt text; banners may use `<picture>` for light/dark themes; on GitHub prefer relative paths or stable hosting.
- **Code**: always label the language (`bash`, `powershell`, `js`, `python`…); avoid bare fenced blocks; keep command comments short; verify paths and quoting after copy-paste.
- **Multiple languages**: put a language switch at the top and cross-link every language version; the default language follows the repository unless the user says otherwise. The English version is a hard sync requirement — see Step 7.
- **No copying**: imitate structure and technique, not sentences. Credit direct quotes from other READMEs; do not copy copyrighted images into the project.

## Step 7: Create and update the English version in sync (mandatory)

**When the user writes in Chinese or the project already has a Chinese README, deliver both a Chinese and an English README by default — not Chinese only.** When updating an existing README, if the repository has an English version, change it in the same round; never update Chinese only and say "English version to follow".

### Files and language switch

- Follow the repository's existing naming instead of inventing a new scheme:
  - Common: Chinese main `README.md` + English `README.en.md` (as this machine's `dsh-requirement-aligner` does).
  - If the main version is English `README.md`, the Chinese version is `README.zh.md` (or an existing `README.zh-CN.md`); if `README.en.md` already exists, edit that rather than creating a second `README_EN.md`.
  - Other languages similarly use suffixes such as `.en.md` / `.zh-CN.md` in the same directory.
- Both files must carry a language switch **near the top, close to the title**, pointing to the right counterpart:
  - Chinese main: `中文 | [English](README.en.md)`
  - English version: `English | [中文](README.md)`
  - If the repository uses `README.zh.md` as the Chinese version of an English main `README.md`, the English side switches with `[中文](README.zh.md)` and the Chinese side back with `[English](README.md)`. A plain text language name or a wrong filename counts as not synced.
- Both files in this skill's own bundle follow the same rule.

### When creating

- Produce both complete READMEs together; do not write Chinese and leave an English placeholder file.
- Decide the structure first (headings, code blocks, tables, alerts) and fill the same skeleton for both. The English version may be tighter, but must not drop install, quick start, docs, license, status warnings, or other substantive information.
- The English version is a **rewrite in the target language**, not literal translation: use natural target-language phrasing; keep product names, package names, commands, code identifiers, URLs, license names, and runtime version numbers unchanged (e.g. `npx @deepseek-ai/dsh web`, `pnpm install` are never translated).

### When updating (sync workflow)

Before changing either file, open and compare the other one, then align in this order:

1. **Structure**: sections added, removed, or renamed are changed in both; heading levels correspond one-to-one (same number of H2s in the same order; section titles follow each language's conventions).
2. **Facts**: version numbers, install commands, code samples, config tables, default addresses, supported platforms, performance numbers, license, and dates match on both sides and come from the same evidence. Old numbers, old commands, and deleted footnotes must not linger in the other language.
3. **Language polish**: change wording last. The English version must read like an English project's own README, not machine translation — avoid literal "powerful and easy to use" filler.
4. **Run checks**: run `scripts/readme_audit.py` on both files. It automatically discovers a sibling localized version (`README.md` ↔ `README.en.md` / `README.zh.md`, or pass `--pair other.md`) and mechanically checks:
   - the heading-level sequence matches in both files;
   - code block counts and the full content of every code block match;
   - both files link to each other near the top, within the first 80 lines.
   This compares structure only. Whether prose was mistranslated or left stale still needs a manual section-by-section pass through the "Bilingual sync" part of the checklist.
5. **Delivery note**: state both file paths and which sections were synced. Skip the other language only when the user explicitly asks for a single language, and warn that the other version will fall behind.

## Step 8: Self-check and deliver

1. Run the mechanical check (when Python 3 is available):

   ```bash
   python <skill-base>/scripts/readme_audit.py path/to/README.md
   ```

   It checks code fences, relative links/images, placeholders, badge walls, empty adjectives, condescending wording, link count, and whether capability boundaries/limits/prerequisites are present — plus heading structure, code-block content, and language-switch links when a paired language version exists. **Exit code 0 only means there are no hard defects; it does not mean the README is good**; whether jargon scares readers off, whether the limits are true, and whether links lead where readers actually want to go still need a manual pass against the checklist.
2. Go through `references/checklist.en.md`: can the first screen be understood in 10 seconds? Does every feature bullet say something concrete? Does it clearly state what the project cannot do, its known limitations, and prerequisites so readers do not waste time? Does the voice sound like a person, with no jargon walls, talking down, or marketing speak? Are there enough links, pointing precisely enough that readers can jump straight to the docs they want? Were install commands actually run? Are status and license truthful and complete? If the repository has an English version, every box in the "Bilingual sync" part must be ticked.
3. On delivery, give the README path(s) — both when bilingual — and list "still needs your input" items (screenshots, real output, benchmark sources, version numbers, license). Do not silently leave `[TODO]` behind.

## Examples and evidence

- `references/patterns.en.md` — techniques extracted from 16 real READMEs (15 highly starred samples plus your HTML Concept Labs README), each with "excerpt / why it works / how to imitate".
- `references/templates.en.md` — ready-to-fill skeletons for the five archetypes.
- `references/checklist.en.md` — pre-delivery checklist.
- `references/research.en.md` — sample, statistics, limitations, and sources (captured 2026-12-22).

## Maintaining this skill

This skill itself is maintained in Chinese and English: `SKILL.md` ↔ `SKILL.en.md`, and `references/{patterns,templates,checklist,research}.md` ↔ the matching `*.en.md` files. Whenever rules, numbers, or links change in either language, update the other language in the same round and run `scripts/readme_audit.py` (it auto-pairs the files and checks heading levels, code blocks, and language-switch links).
