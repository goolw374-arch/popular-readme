[中文](README.md) | English

# popular-readme

**Turn the README patterns of highly starred GitHub repositories into a skill your coding agent can execute.**

[![CI](https://github.com/goolw374-arch/popular-readme/actions/workflows/check.yml/badge.svg)](https://github.com/goolw374-arch/popular-readme/actions/workflows/check.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-2ea44f?style=flat-square)](LICENSE)
[![Python 3.8+](https://img.shields.io/badge/Python-3.8%2B-3776AB?style=flat-square&logo=python&logoColor=white)](https://www.python.org/)
[![Agent Skill](https://img.shields.io/badge/Agent%20Skill-SKILL.md-6f42c1?style=flat-square)](SKILL.md)

<img src="assets/banner.svg" alt="popular-readme: README patterns from 49 starred repositories, distilled into an executable agent skill" width="100%">

[What it does](#what-it-does) · [Quick start](#quickstart) · [Usage](#usage) · [Limits](#limits) · [Learn more](#learn-more)

`popular-readme` is a README-writing skill for AI coding agents: read the repository for facts first, then write the first screen, capabilities and boundaries, voice, shortcut links, and synchronized Chinese/English versions — and finish with a mechanical audit script. It comes from a sampled analysis of READMEs from 49 highly starred GitHub repositories, distilled into an 8-step workflow, 5 archetype skeletons, and 16 real examples.

[→ Start with the main rules: SKILL.md](SKILL.md) · [→ See all 16 examples broken down](references/patterns.en.md)

<a id="what-it-does"></a>

## What it does

- **An 8-step writing workflow**: gather facts → first screen → pick an archetype → section-by-section writing → capabilities and boundaries → voice and links → Chinese/English sync → audit and delivery, with actionable rules and counterexamples at each step.
- **5 README archetypes**: library / framework / SDK, app / self-hosted / CLI, list / learning resources / Awesome, opinionated / agent skills, and mature infrastructure / large platform — copy a skeleton, then trim it for the project.
- **Boundaries and voice built in**: state what the project cannot do, who it is not for, and what it requires; talk like a person instead of piling up architecture essays, complex jargon, and marketing speak.
- **Links as navigation**: every "want to know more" hook gets a contextual link, badges double as shortcuts, and the README ends with an annotated "Learn more" index.
- **English version is a hard sync requirement**: deliver Chinese and English READMEs together with a language switch at the top; heading levels, code blocks, versions, numbers, and the link map align across both.
- **A runnable mechanical audit**: `scripts/readme_audit.py` checks code fences, relative links/images, placeholders, badge count, empty hype words and condescending wording, capability boundaries, and link count; it also auto-pairs Chinese/English files to compare heading levels, code blocks, and language-switch links.

[→ Not sure which archetype fits? See the skeletons and examples](references/templates.en.md)

<a id="quickstart"></a>

## Quick start

You need an Agent Skills environment that loads `SKILL.md` (for example, DeepSeek Harness); the audit script additionally needs Python 3.8+. There are no third-party dependencies.

**macOS / Linux / WSL**

```bash
git clone https://github.com/goolw374-arch/popular-readme.git ~/.agents/skills/popular-readme
```

**Windows PowerShell**

```powershell
git clone https://github.com/goolw374-arch/popular-readme.git "$HOME\.agents\skills\popular-readme"
```

Other agents: put the repository in the skills directory your agent recognizes; DeepSeek Harness also accepts `~/.dsh/skills/popular-readme`. Once installed, tell your agent:

`Use popular-readme to write a README for this repository and create the English version in sync.`

[→ Walk the pre-delivery checklist to confirm the README is ready](references/checklist.en.md)

<a id="usage"></a>

## Usage

No commands to memorize — just ask your agent in natural language:

- **Write a new README**: `Use popular-readme to write a README for this repository and create the English version in sync.`
- **Rewrite an existing README**: `Improve this README with popular-readme: keep real facts, remove the jargon wall, add limits and links.`
- **Sync the bilingual pair**: `Update README.en.md so its headings, code blocks, and links stay in sync with README.md.`
- **Audit only, no rewrite**: `Run scripts/readme_audit.py on README.md and README.en.md.`

You can also run the mechanical audit yourself:

```bash
python scripts/readme_audit.py README.md
```

It automatically discovers the sibling `README.en.md` and checks both together. Result for this repository's README (last line):

```text
结果: 0 个错误, 0 个警告, 0 条提示
```

<a id="limits"></a>

## Limits and boundaries

- **It does not read your repository for you**: real commands, screenshots, versions, and license facts must come from the repository or from you; without material it leaves `[TODO]` or asks first instead of inventing selling points.
- **The script only checks mechanical items**: exit code 0 does not mean the README is good; whether jargon scares readers away, whether limits are true, and whether links lead where readers want to go still need a manual pass with the [checklist](references/checklist.en.md).
- **Not a one-click marketing copy generator**: it is for GitHub project READMEs, not a replacement for your website, full docs, blog posts, or papers; it will not exaggerate or hide limits to attract readers.
- **The sample is biased**: the rules come from 49 top-tier repositories captured on 2026-12-22 (127,871–570,491 stars, a purposive sample by type, not a random sample); star counts and READMEs change, see the [research notes and limitations](references/research.en.md).
- **Only Chinese and English are hard requirements today**: `SKILL.md` is the Chinese primary file and `SKILL.en.md` is its English equivalent; other languages can follow the same rules, but no complete skeletons are built in yet.
- **Not for you if**: you will not provide project facts and want one-click beautiful fluff, or you need automatic translation into 20+ languages.
- **What you need**: an environment that loads Agent Skills; Python 3.8+ for the audit script; Git to clone.

<a id="learn-more"></a>

## Learn more

- 📖 **[SKILL.md](SKILL.md)** — the main rules: 8-step workflow, first screen, archetype selection, section writing, boundaries, voice, links, and bilingual sync.
- 🌍 **[SKILL.en.md](SKILL.en.md)** — the English equivalent of the main file.
- 🧩 **[16 real READMEs broken down](references/patterns.en.md)** · [中文](references/patterns.md) — excerpts, why they work, how to imitate; includes React, OpenClaw, n8n, and HTML Concept Labs.
- 🏗️ **[Five README archetype skeletons](references/templates.en.md)** · [中文](references/templates.md) — ready-to-fill templates with limits sections and annotated Learn more indexes.
- ✅ **[Pre-delivery checklist](references/checklist.en.md)** · [中文](references/checklist.md) — tick through facts, first screen, boundaries, format, links, voice, and bilingual sync.
- 🔬 **[Research notes](references/research.en.md)** · [中文](references/research.md) — statistics for the 49 samples, qualitative findings, reproduction commands, and limitations.
- 🩺 **[readme_audit.py](scripts/readme_audit.py)** — the mechanical audit script, standard library only, zero third-party dependencies.
- ⚖️ **[MIT License](LICENSE)** — free to use, modify, and distribute; keep the copyright and license notice.

<a id="contributing"></a>

## Contributing

Questions, ideas, or usage feedback are welcome in [GitHub Discussions](https://github.com/goolw374-arch/popular-readme/discussions); for confirmed bugs or concrete improvements, open an [Issue](https://github.com/goolw374-arch/popular-readme/issues) or a [PR](https://github.com/goolw374-arch/popular-readme/pulls). Contributions that add new highly starred samples, correct stale data, improve the audit rules, or refine the English translation are welcome. When changing any Chinese/English document, update the other language in the same round and run:

```bash
python scripts/readme_audit.py SKILL.md
```

CI also checks the README and skill docs on every push (see the [workflow](.github/workflows/check.yml)).

## License

[MIT License](LICENSE). © 2026 popular-readme contributors.
