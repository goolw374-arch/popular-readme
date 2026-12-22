# 五类 README 骨架

[中文](templates.md) | [English](templates.en.md)

用法：按项目类型挑一个骨架，把 `{…}` 换成从仓库里核实过的事实；用不到的小节**整节删除**，不要留着占位符交付。每节标题可按项目语境改写（中文项目用中文标题）。

双语要求：见 `SKILL.md` 的「链接与双语」硬性规则。用户用中文提需求或项目已有中文 README 时，默认同时产出中文主版本 `README.md` 与英文版 `README.en.md`（或跟随仓库既有命名），两份顶部都要有语言切换并互链。下面的骨架以英文内容为例，两种语言版本共用同一骨架并逐节对齐；每个骨架里的语言切换行是占位符，交付前换成真实链接。

边界与语气：每个骨架都留了限制/边界小节，**不要只写能做什么**；把做不到什么、对谁不合适、需要什么条件用 2–4 条说清楚。语气照 `SKILL.md` 的「三条硬约束」说人话；详细技术原理、复杂术语和全量 API/配置参考留在文档里，不要劝退第一次听说项目的读者。

链接与导航：正文里每个「想深入了解」的钩子都放一个描述性链接（对应文档、子页或锚点），徽章指向真实有用的页面，结尾放「Learn more / 更多内容」索引。参考 `patterns.md` 第 16 条的链接写法。

---

## A. 库 / 框架 / SDK

适合：React、Transformers、shadcn/ui、工具函数库、SDK。目标长度 80–200 行。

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

**不要做**：把整份 API 参考搬进来；写没有细节的「高性能、易用、可扩展」；在开头堆超过 4 个徽章；只写优点不写限制；把架构、算法或未解释的术语搬进来。

---

## B. 应用 / 自托管产品 / CLI

适合：Open WebUI、n8n、Ollama、Excalidraw、MarkItDown、桌面应用、命令行工具。目标长度 150–400 行。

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

**不要做**：把七八种安装方式平铺在最前面；没有截图的自托管 UI 产品；不提前置条件；不说明安装完会发生什么；把限制、隐私/遥测或付费边界藏起来。

---

## C. 清单 / 学习资源 / Awesome

适合：build-your-own-x、free-programming-books、developer-roadmap、HelloGitHub 这类内容即产品的仓库。长度由内容决定，README 可当门面，明细拆到子文件。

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

**不要做**：只有裸链接没有说明；把收录规则藏在 Issue 模板里；在 README 顶部放一大段与使用无关的愿景；在清单里堆读者看不懂的术语或长篇原理。

---

## D. 观点型 / Agent skills / 方法论

适合：mattpocock/skills、superpowers、ECC，以及个人维护的工具集。目标长度 150–400 行。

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

**不要做**：只有观点没有用法；用攻击具体同行的方式代替解释差异；折叠块里塞多步长教程；用居高临下或营销腔代替说人话。

---

## E. 成熟基础设施 / 大型平台（导航页型）

适合：已经拥有成熟官网/独立文档站的项目，如 Kubernetes、Go、VS Code、Next.js。目标长度 50–200 行。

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

**不要做**：重复官网已有的教程；给一个庞大文档站做完整目录镜像；忘记告诉读者「使用」和「开发」是两个不同入口；只写优点不写适用边界。
