# Five README skeletons

[中文](templates.md) | [English](templates.en.md)

How to use: pick a skeleton that fits the project type and replace `{…}` with facts verified in the repository. **Delete any section you do not need** rather than shipping placeholders. Section titles may be adapted to the project's context (use the project's language for its README).

Bilingual requirement: see the "Links and bilingual sync" rule in `SKILL.md`. When the user writes in Chinese or the project already has a Chinese README, deliver both a Chinese `README.md` and an English `README.en.md` by default (or follow the repository's existing naming); both files carry a language switch near the top that links to each other. The skeletons below use English content as the example; both language versions share the same skeleton and are aligned section by section. The language-switch line inside each skeleton is a placeholder — replace it with real links before delivery.

Boundaries and voice: every skeleton includes a limits/boundaries section — **do not list only what the project can do**. Use 2–4 plain bullets to state what it cannot do, who it is not for, and what it requires. Follow the "Three hard rules" in `SKILL.md` for voice and talk like a human; keep detailed technical principles, complex jargon, and the full API/config reference in the docs instead of scaring away readers who are hearing about the project for the first time.

Links and navigation: give every "want to know more" hook in the prose a descriptive link (matching doc, subpage, or anchor), point badges at real useful pages, and end with a "Learn more" index. See pattern 16 in `patterns.en.md` for the linking style.

---

## A. Library / framework / SDK

Best for: React, Transformers, shadcn/ui, utility libraries, SDKs. Target length: 80–200 lines.

````markdown
# {Project}
{Language switch: e.g. 中文 | [English](README.en.md)}

{Project} is a {category} for {audience} that {core job}. {One differentiating fact with a concrete noun or number}.

[![CI](https://github.com/{org}/{repo}/actions/workflows/{ci}.yml/badge.svg)](https://github.com/{org}/{repo}/actions/workflows/{ci}.yml)
[![npm](https://img.shields.io/npm/v/{pkg})](https://www.npmjs.com/package/{pkg})
[![License](https://img.shields.io/github/license/{org}/{repo})](LICENSE)

[Docs]({docs URL}) · [Quick start]({quickstart URL or #quick-start}) · [Examples]({examples URL})

## Why {Project}

- **{Benefit label}:** {concrete explanation with the mechanism behind it}.
- **{Benefit label}:** {concrete explanation}.
- **{Benefit label}:** {concrete explanation}.

{Want the full picture? Read [how {Project} compares with {alternative}]({URL}) or browse [real examples]({URL}).}

## Limitations / Not for you

- {What it intentionally does not do, or who should not pick it}.
- **Requires:** {runtime, OS, hardware, account, or network prerequisites}.
- {Known limitation or trade-off; mark planned work as planned}.

{Link to the full limitations or design notes if they exist.}

## Installation

Requires {runtime} ≥ {version}.

```bash
{install command}
```

## Quick start

```js
{smallest example that actually runs}
```

{What the example does and what the reader should see.} Continue with the [Getting Started guide]({URL}).

## Documentation and more

- 📖 **[Getting started]({URL})** — {what you will build or learn in 10 minutes}.
- 🧩 **[Examples]({URL})** — {real projects or snippets built with {Project}}.
- 📚 **[API reference]({URL})** — {every option and type, kept up to date}.
- ❓ **[FAQ]({URL})** — {common setup questions and migration notes}.

## Contributing

Contributions are welcome. Read [CONTRIBUTING.md](CONTRIBUTING.md) first; [good first issues]({URL}) are a good place to start.

## License

[{License name}](LICENSE) © {year} {holder}
````

**Avoid**: copying an entire API reference into the README; writing detail-free "high-performance, easy-to-use, extensible"; piling more than four badges at the top; listing only strengths; moving architecture, algorithms, or unexplained jargon into the README.

---

## B. App / self-hosted product / CLI

Best for: Open WebUI, n8n, Ollama, Excalidraw, MarkItDown, desktop apps, command-line tools. Target length: 150–400 lines.

````markdown
# {Project}
{Language switch: e.g. 中文 | [English](README.en.md)}

{One sentence: what it is + who it is for + the outcome it gives.}

![{Real screenshot or GIF of the product doing its main job}]({image path or stable URL})

[![Release](https://img.shields.io/github/v/release/{org}/{repo})]({releases URL})
[![License](https://img.shields.io/github/license/{org}/{repo})](LICENSE)

[Docs]({URL}) · [Quick start](#quick-start) · [Website]({URL}) · [Community]({URL})

> [!NOTE]
> {Only if true: preview status, breaking-change warning, security note, or telemetry disclosure. Otherwise delete.}

## Why {Project}

- **{Outcome 1}:** {concrete capability, with a number/format/shortcut if you have one}.
- **{Outcome 2}:** {concrete capability}.
- **{Outcome 3}:** {concrete capability}.
- **{Outcome 4}:** {concrete capability}.

{Want the details? Read the [architecture overview]({URL}) or take the [feature tour]({URL}).}

## Limitations and requirements

- **Requires:** {OS, runtime version, Docker, GPU/VRAM, account, or network access}.
- **Not for you if:** {the reader for whom this is a poor fit}.
- **Known limits:** {what it cannot do yet or does not do by design; mark planned work as planned}.

## Quick start

### {Platform / install method 1}

{Prerequisites: runtime version, Docker, GPU, account…}

```bash
{fastest verified command}
```

{What happens next: “Open {URL} and …”, “The output is …”.}

### {Platform / install method 2}

```powershell
{verified command for this shell}
```

Other ways to run: [{Docker}]({URL}) · [{From source}]({URL}) · [{Manual install}]({URL}).

## Usage

```bash
{smallest real invocation}
```

{Input → output / screenshot.} For {advanced scenario}, see [{guide title}]({URL}).

## Configuration

{Only the minimum required settings, or a short table of the 3–5 most-used options, each linking to the full reference.}

## What you can do with {Project}

- [{Task / use case}]({guide URL})
- [{Task / use case}]({guide URL})

## Learn more

- 🚀 **[Self-hosting guide]({URL})** — {Docker, reverse proxy, backups, and upgrades}.
- ⚙️ **[Configuration reference]({URL})** — {all options and their defaults}.
- 🧩 **[Tutorials and examples]({URL})** — {walkthroughs for common workflows}.
- ❓ **[FAQ]({URL})** — {troubleshooting and common pitfalls}.
- 🗺️ **[Roadmap]({URL})** — {what is planned and what is not}.

## Community and support

- [{Discussions / Discord / Forum}]({URL})
- [Report a bug]({issues URL})

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Security issues: follow [SECURITY.md](SECURITY.md) instead of opening a public issue.

## License

[{License name}](LICENSE). {Optional: “{Product} is free to use; hosted cloud features are separate.” only if true.}
````

**Avoid**: flattening seven or eight install methods at the top; shipping a self-hosted product UI without a screenshot; omitting prerequisites; failing to say what happens after installation; hiding limits, privacy/telemetry facts, or paid boundaries.

---

## C. List / learning resources / Awesome

Best for: content-is-the-product repositories such as build-your-own-x, free-programming-books, developer-roadmap, and HelloGitHub. Length is driven by content; the README can be the storefront with details split into sub-files.

````markdown
# {List title}
{Language switch: e.g. 中文 | [English](README.en.md)}

{One sentence: a curated list of {topic} for {audience}.}

[Search all {N} entries]({search URL}) · [Website]({URL}) · [Submit an entry]({CONTRIBUTING.md or issues URL})

## How to use

{How the list is organized; what inclusion means; how often it is updated (e.g. “Updated every month”).}

## What this list does not include

- {Out-of-scope entries, e.g. paid-only resources, abandoned projects, or topics covered elsewhere}.

## Contents

- [{Category 1}](#{category-1})
- [{Category 2}](#{category-2})
- [{Category 3}](#{category-3})

## {Category 1}

- [{Resource name}]({URL}) — {one concrete sentence on what it covers or who it helps}.
- [{Resource name}]({URL}) — {one concrete sentence}.

## {Category 2}

- [{Resource name}]({URL}) — {one concrete sentence}.

## Learn more

- 📖 **[Selection criteria]({URL})** — {what gets included and how entries are checked}.
- 🤝 **[How to contribute]({CONTRIBUTING.md})** — {what makes a good submission}.
- 🔎 **[Search all entries]({URL})** — {filter by topic, language, or level}.
- 🙏 **[Contributors and credits]({URL})** — {the people maintaining this list}.

## Contributing

{What gets accepted, what doesn't, and how to submit.} Read [CONTRIBUTING.md](CONTRIBUTING.md).

## Translations

- [{Language}]({URL})

## License

[{License name}](LICENSE)
````

**Avoid**: bare links with no explanation; hiding inclusion criteria in an issue template; opening with a long vision statement unrelated to using the list; piling jargon or long theory into the list.

---

## D. Opinionated / Agent skills / methodology

Best for: mattpocock/skills, superpowers, ECC, and personally maintained tool sets. Target length: 150–400 lines.

````markdown
# {Project or position title}
{Language switch: e.g. 中文 | [English](README.en.md)}

{One-line stance in your own voice: what it is and what it refuses to be.}

{2–3 sentences on the problem with the status quo and why you built this.}

{What it is made of and why that design is credible (small, composable, tested, used by you daily…).}

## Installation ({30-second setup})

Pick one per {agent/platform}; installing more than one duplicates everything.

<details>
<summary><strong>{Platform 1}</strong></summary>

```bash
{verified command}
```

</details>

<details>
<summary><strong>{Platform 2}</strong></summary>

```bash
{verified command}
```

</details>

## Why {name} exists

- **{Principle 1}:** {explanation}.
- **{Principle 2}:** {explanation}.

{Want the longer story? Read [why {name} exists]({URL}).}

## Trade-offs and limitations

- **Not for you if:** {the reader who would be better served by another approach}.
- **Requires:** {agent/model/platform, setup steps, or time cost}.
- **Limits:** {what it does not do or does not guarantee}.

## How it works

1. {Step one}
2. {Step two}
3. {Step three}

```text
{Short real example prompt, command, or workflow}
```

## What's inside

| {Piece} | What it does |
| --- | --- |
| {name} | {one line} |
| {name} | {one line} |

## Learn more

- 📖 **[The full guide]({URL})** — {how to use {name} step by step}.
- 🧩 **[Workflow examples]({URL})** — {real prompts and the skills they trigger}.
- ❓ **[FAQ]({URL})** — {common questions, limitations, and fixes}.
- 🤝 **[Contributing](CONTRIBUTING.md)** — {how to adapt or add your own}.

## Community / Contributing

{How to ask questions, report problems, contribute.}

## License

[{License name}](LICENSE)
````

**Avoid**: having opinions without usage; attacking specific peers instead of explaining the difference; stuffing multi-step tutorials into collapsed blocks; using a condescending or marketing tone instead of plain speech.

---

## E. Mature infrastructure / large platform (navigation page)

Best for: projects that already have a mature website or docs site, such as Kubernetes, Go, VS Code, and Next.js. Target length: 50–200 lines.

````markdown
# {Project}
{Language switch: e.g. 中文 | [English](README.en.md)}

{One sentence: what it is and its scope.}

[{Project} website]({URL}) · [Documentation]({URL}) · [Community]({URL})

- **Using {Project}?** Start with [{getting started / user docs}]({URL}).
- **Developing {Project}?** Read [{developer guide}]({URL}) and [CONTRIBUTING.md](CONTRIBUTING.md).
- **Need help?** Ask in [{forum / discussions}]({URL}).
- **Found a vulnerability?** Follow [SECURITY.md](SECURITY.md); do not open a public issue.

## Scope and constraints

- {Optional: what the project does not cover, prerequisites, or where to check requirements and known issues}.

## Learn more

- 📖 **[User documentation]({URL})** — {install, configure, and operate {Project}}.
- 🛠️ **[Developer guide]({URL})** — {build from source, run tests, and contribute}.
- 🗺️ **[Roadmap / release schedule]({URL})** — {what is coming next}.
- ❓ **[FAQ / troubleshooting]({URL})** — {common questions and known issues}.

## Contributing

{Short welcome + link to guidelines, good first issues, code of conduct.}

## Community

{Where the community actually is.}

## Governance / Roadmap

{Only if the project has public governance or roadmap worth linking.}

## License

[{License name}](LICENSE)
````

**Avoid**: repeating tutorials already on the website; mirroring an entire large docs site's table of contents; forgetting to tell readers that "using" and "developing" are two different entry points; listing only strengths without stating scope and constraints.
