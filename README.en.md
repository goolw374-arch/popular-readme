[中文](README.md) | English

# popular-readme

**Teach your coding agent to write READMEs like the best projects on GitHub.**

[![CI](https://github.com/goolw374-arch/popular-readme/actions/workflows/check.yml/badge.svg)](https://github.com/goolw374-arch/popular-readme/actions/workflows/check.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-2ea44f?style=flat-square)](LICENSE)
[![Python 3.8+](https://img.shields.io/badge/Python-3.8%2B-3776AB?style=flat-square&logo=python&logoColor=white)](https://www.python.org/)
[![Agent Skill](https://img.shields.io/badge/Agent%20Skill-SKILL.md-6f42c1?style=flat-square)](SKILL.md)

<img src="assets/banner.svg" alt="popular-readme: a writing skill built from the READMEs of 49 starred GitHub repositories" width="100%">

[What it does](#what-it-does) · [Less AI flavor](#humanizer) · [Quick start](#quickstart) · [Usage](#usage) · [Limits](#limits) · [Learn more](#learn-more)

`popular-readme` is a README-writing skill for coding agents. Let it read your repository first, then write: open with what the project is, cover what it can and cannot do, put links where a curious reader would look for them, and finish with matching Chinese and English versions.

The advice comes from reading 49 highly starred READMEs on GitHub, with 16 real examples you can compare against.

[→ See how it works and what it insists on: SKILL.md](SKILL.md) · [→ Or browse the 16 examples first](references/patterns.en.md)

<a id="what-it-does"></a>

## What it does

- It starts in the repository: install commands, runtime versions, sample output, screenshots, and the license all come from there. When something is missing, it asks instead of making it up.
- It gets the opening right. A few lines tell you what the project is, who it is for, and how to start it. Screenshots go up front when they help.
- It picks a shape that fits. A library, a desktop app, a list of resources, a bundle of agent skills, or a large mature project each gets a different skeleton you can adapt.
- It says what the project cannot do. Who it is not for, what you need before running it, and the rough edges worth knowing go near the top, not at the bottom.
- It links out generously. If a sentence makes you want to know more, the next step sits right beside it; the end of the README adds a short list of where to go next.
- It keeps the English version in step with the Chinese one, so headings, code, numbers, and links do not drift apart.
- Before delivery it runs `scripts/readme_audit.py` to catch dead links, leftover TODOs, empty hype, and Chinese/English code blocks that no longer match. The rest still needs a human read.

[→ See what the five skeletons look like](references/templates.en.md)

<a id="humanizer"></a>

## Still sounds like AI? Run it through a humanizer

This skill teaches the agent to write clearly. Sentences can still come out too neat and template-shaped, though. Pair it with a skill built for that last pass:

- [Humanizer-zh](https://github.com/op7418/Humanizer-zh) for Chinese drafts. It softens stock phrasing, translationese, and padded parallel structures without changing facts or numbers.
- [humanizer](https://github.com/blader/humanizer) for English drafts. Same idea, written for English.
- Both are MIT-licensed. They edit expression only, leaving commands, numbers, and links untouched. They do not identify the author and cannot promise a pass on any AI detector.

Install them into the skills directory your agent reads (DeepSeek Harness uses `~/.agents/skills`; skip any you already have):

```bash
git clone --depth 1 https://github.com/op7418/Humanizer-zh.git ~/.agents/skills/humanizer-zh
git clone --depth 1 https://github.com/blader/humanizer.git ~/.agents/skills/humanizer
```

After the first draft, have the agent load `humanizer-zh` for the Chinese version and `humanizer` for the English one in the same conversation; no second window or second agent needed. The order is `popular-readme` for structure and facts first, then the two humanizers take turns on expression, then `scripts/readme_audit.py` checks both files again. They hand off one after another rather than editing the same draft at once. This README went through the same pass.

<a id="quickstart"></a>

## Quick start

Drop the repository into the skills directory your agent reads. The paths below use DeepSeek Harness's `~/.agents/skills`; swap in your agent's directory if it uses another one. The audit script needs Python 3.8+, and nothing else.

**macOS / Linux / WSL**

```bash
git clone https://github.com/goolw374-arch/popular-readme.git ~/.agents/skills/popular-readme
```

**Windows PowerShell**

```powershell
git clone https://github.com/goolw374-arch/popular-readme.git "$HOME\.agents\skills\popular-readme"
```

Once it is in place, tell your agent:

`Use popular-readme to write a README for this repository and create the English version in sync.`

[→ Want to check it yourself before shipping? Walk the checklist](references/checklist.en.md)

<a id="usage"></a>

## Usage

No commands to memorize. Ask in plain language:

- **First draft**: `Use popular-readme to write a README for this repository and create the English version in sync.`
- **Include the humanizer pass**: `Write a Chinese and English README for this repository with popular-readme. Before delivery, load humanizer-zh for the Chinese draft and humanizer for the English draft; change expression only, leave facts, commands, and links alone.`
- **Rewrite an old one**: `Improve this README with popular-readme: keep real facts, remove the jargon wall, add limits and links.`
- **Sync only the English file**: `Update README.en.md so its headings, code blocks, and links match README.md.`
- **Audit only**: `Run scripts/readme_audit.py on README.md and README.en.md.`

Or run the audit yourself:

```bash
python scripts/readme_audit.py README.md
```

It also picks up the `README.en.md` next to it and compares the pair. This is what it reports for this README (last line):

```text
结果: 0 个错误, 0 个警告, 0 条提示
```

<a id="limits"></a>

## Limits and boundaries

- It does not read the repository for you. Real commands, screenshots, versions, and license facts have to come from the repository or from you. If nothing is there yet, it asks instead of inventing a story.
- The audit only checks what a script can check. A clean run does not mean the README reads well. Jargon, a stiff tone, and links that miss what readers want still need your eye and the [checklist](references/checklist.en.md).
- It is not a marketing copy generator. It writes GitHub project READMEs, not your website, full docs, blog posts, or papers, and it will not hide limits to make the project sound better.
- The advice leans toward big repositories. The 49 samples are top-tier projects picked by type, not a random draw. They were captured on 2026-12-22; stars and READMEs move on. Details and bias are in the [research notes](references/research.en.md).
- Chinese and English are the two languages currently kept in sync. `SKILL.md` is the Chinese main file and `SKILL.en.md` its English counterpart. Other languages can follow the same rules, but there are no complete skeletons yet.
- If you want one click to produce polished fluff, or automatic translation into 20+ languages, this is not the tool for you.
- What you need: an agent environment that loads `SKILL.md`, Python 3.8+ for the audit script, and Git to clone.

<a id="learn-more"></a>

## Learn more

- 📖 **[SKILL.md](SKILL.md)** — how it works day to day and what it insists on.
- 🌍 **[SKILL.en.md](SKILL.en.md)** — the same file in English.
- 🧩 **[16 real READMEs broken down](references/patterns.en.md)** · [中文](references/patterns.md) — excerpts, why they work, how to imitate the move; includes React, OpenClaw, n8n, and HTML Concept Labs.
- 🏗️ **[Five README templates](references/templates.en.md)** · [中文](references/templates.md) — fill-in-the-blank skeletons with room for limits and a "Learn more" index.
- ✅ **[Pre-delivery checklist](references/checklist.en.md)** · [中文](references/checklist.md) — tick your way through facts, opening, limits, voice, links, and the bilingual pair.
- 🔬 **[Research notes](references/research.en.md)** · [中文](references/research.md) — stats for the 49 samples, what they suggest, how to rerun the numbers, and where the sample is weak.
- 🩺 **[readme_audit.py](scripts/readme_audit.py)** — the audit script. Python standard library only.
- ⚖️ **[MIT License](LICENSE)** — use it, change it, ship it; keep the notice.

<a id="contributing"></a>

## Contributing

Have an idea, hit a bug, or find the flow awkward? Start a thread in [GitHub Discussions](https://github.com/goolw374-arch/popular-readme/discussions). Once a bug is confirmed or you have a concrete change in mind, open an [Issue](https://github.com/goolw374-arch/popular-readme/issues) or a [PR](https://github.com/goolw374-arch/popular-readme/pulls). New samples, stale-number fixes, audit tweaks, and English edits are all welcome.

When you change a Chinese or English doc, update both and run:

```bash
python scripts/readme_audit.py SKILL.md
```

CI runs the same checks over the README and skill docs on every push, as defined in the [workflow](.github/workflows/check.yml).

## License

[MIT License](LICENSE). © 2026 popular-readme contributors.
