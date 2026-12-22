# 16 个 README 的写法拆解（15 个高星样本 + 你的 HTML 概念实验室）

[中文](patterns.md) | [English](patterns.en.md)

> 原文摘录取自 GitHub 默认分支 README（抓取日期 2026-12-22），为控制篇幅只截取关键句。链接指向对应仓库；引用仅用于学习结构，写自己的 README 时请换用自己的事实和措辞。

## 1. React：一句话定义 + 三条「标签：解释」

**原文摘录**（[react/react](https://github.com/react/react)）

> React is a JavaScript library for building user interfaces.
>
> * **Declarative:** React makes it painless to create interactive UIs…
> * **Component-Based:** Build encapsulated components that manage their own state…
> * **Learn Once, Write Anywhere:** We don't make assumptions about the rest of your technology stack…

**为什么有效**：第一句就是「名词 + 类别 + 用途」，没有形容词。三条特点各用加粗标签开头，每条只讲一个设计取舍。README 很短，随后把安装、文档、示例都导向官网。

**怎么仿**
- 第一句：`{Project} is a {category} for {audience} that {core job}.`
- 选 2–4 个真正不同的特点，用 `**标签：** 具体解释`，不要写「高性能、易用、可扩展」。
- 读完第一屏要有下一步入口：`Learn how to use {Project} in your project → {docs URL}`。

## 2. MarkItDown：具体定位 + 支持范围 + 醒目的安全提示

**原文摘录**（[microsoft/markitdown](https://github.com/microsoft/markitdown)）

> MarkItDown is a lightweight Python utility for converting various files to Markdown for use with LLMs and related text analysis pipelines.
>
> > [!IMPORTANT]
> > MarkItDown performs I/O with the privileges of the current process… Sanitize your inputs in untrusted environments…

紧接着是「MarkItDown currently supports the conversion from:」的 PDF、PowerPoint、Word、Excel、音频等清单，以「… and more!」收尾。

**为什么有效**：一句话交代语言、形态（utility）和输入输出；再给同类对比（textract）与可验证的支持范围。安全提示用 GitHub alert 语法放在开头，而不是藏到文档深处。

**怎么仿**
- 定位句里放具体名词：`a {language} {type} that turns {input} into {output}`。
- 支持范围列清单，但不把功能表做成没有重点的字典。
- 有安全边界、隐私影响、破坏性默认值时，第一屏用 `> [!IMPORTANT]` 或 `> [!WARNING]` 明说。

## 3. OpenClaw：第一屏把「是什么、凭什么、怎么装」一次说清

**原文摘录**（[openclaw/openclaw](https://github.com/openclaw/openclaw)）

> # OpenClaw 🦞 — Your assistant, on your devices, in your chats
>
> OpenClaw is an open-source AI assistant that runs on your own computer and meets you in the channels you already use: Discord, iMessage, Slack, Teams, Telegram, WhatsApp, and 20+ more, plus native apps for macOS, iOS, Android, Windows, and Linux. …
>
> **Yours, with no catch.** State, memory, and credentials live on your hardware…

第一屏顺序：标语式 H1 → 明暗双主题 banner（`<picture>`）→ 徽章行（CI、npm、Node、License、Discord）→ 定位段 → 信任点 → 链接行（Website · Docs · Getting started · FAQ）→ `## Install`（bash 与 PowerShell 分开）→ `## Quick start`。

**为什么有效**：定位段全是可核对的具体项（渠道名、平台名、「20+ more」），不是「全能强大」。信任与遥测单独成段并加粗标题，读者不用猜。安装是两种系统各自一条命令，其余部署方式只给文档链接。

**怎么仿**
- 用「你熟悉的渠道/平台/格式」列举来定义产品，而不是堆抽象形容词。
- 第一屏末尾放一行主入口；安装块按平台分开。
- 安装后给一个 1–2 步的 quick start，并告诉读者成功时看到什么。

## 4. Dify：用收益做标题，用一句话说清产品

**原文摘录**（[langgenius/dify](https://github.com/langgenius/dify)）

> # Build AI agents and workflows with Dify
>
> Use Dify's open-source visual editor to connect models, tools, and data. Publish a web app or API.

下面一行 CTA：`Try Dify Cloud · Self-host with Docker · Documentation`，然后是一张产品截图和语言切换列表。

**为什么有效**：H1 不是「Dify」，而是用户想做成的事；产品名落在标题末尾。副标题只讲形态和动作，CTA 同时覆盖「想马上试」与「想自部署」两种读者。

**怎么仿**
- H1 可以写 `{动词短语}，用 {Project}`；若项目名已足够知名，直接用名字 + 一句定位即可。
- 标题下紧接 1–2 行说明 + 2–4 个入口链接，其中至少一个是最短成功路径。
- 入口行里的每个词都是可点击的动作，不放「了解更多」。

## 5. Excalidraw：徽章不抢戏，功能条条有细节

**原文摘录**（[excalidraw/excalidraw](https://github.com/excalidraw/excalidraw)）

> An open source virtual whiteboard with a hand-drawn style, collaborative and end-to-end encrypted.
>
> ## Features
> - 💯 **Free and open source**: MIT licensed.
> - 🎨 **Infinite canvas**: zoom and pan without running out of room, with a minimap to find your way around.
> - ⚒️ **Wide range of tools**: rectangle, diamond, ellipse, arrow, line, free-draw, text, sticky notes, frames, web embeds, laser pointer, eraser and more.
> - ➡️ **Arrows that follow your shapes**: arrow binding, labeled arrows and elbow arrows.
> - 🔀 **Flowcharts from the keyboard**: Ctrl/Cmd+arrow keys add the next node, Alt+arrow keys move between nodes.

**为什么有效**：banner 的 alt 文本先给出完整定位；链接栏只有 5 个。每条功能 = emoji + 加粗概念 + 冒号后的**具体机制**（快捷键、支持的图形、导出格式）。读完能想象出使用场景。

**怎么仿**
- 功能列表写成 `**概念**: 具体能做什么（对象、动作、限制、快捷键、格式）`。
- 每条只讲一个卖点；写不出细节的条目删掉。
- 徽章保留 license、下载量、CI 等；链接栏一行放完，别做三行「社交按钮墙」。

## 6. Ollama：五个词的收益句 + 按平台下载

**原文摘录**（[ollama/ollama](https://github.com/ollama/ollama)）

> Start building with open models. Access the latest releases locally or in the cloud with complete privacy.
>
> ## Download
> ### macOS
> ```shell
> curl -fsSL https://ollama.com/install.sh | sh
> ```
> or [download manually](https://ollama.com/download/Ollama.dmg)

Windows、Linux、Docker 各有自己的块或说明，之后是 Libraries（Python/JS SDK）与 Community 链接。

**为什么有效**：两句文案给出动作、对象和收益（local/cloud、privacy）。没有把安装混成一段；每个平台读者只读自己的那一块，命令可直接复制，同时提供离线安装包链接。

**怎么仿**
- 定位可写为：`{动词} {产品价值}。{在哪里用}，{实现什么收益}。`
- 安装区按操作系统/包管理器/容器分小节，标题就是用户的环境名。
- 每个平台给「最快命令」+「手动下载链接」；不要只贴脚本而不说脚本做什么。

## 7. n8n：能力用结果说话，Quick Start 给到能打开界面

**原文摘录**（[n8n-io/n8n](https://github.com/n8n-io/n8n)）

> Fair-code platform to build and deploy AI agents and workflows. Combine a visual canvas with custom code, run it self-hosted or in the cloud, and connect to 1500+ integrations.
>
> ## Key Capabilities
> - **Code When You Need It**: Combine visual building with JavaScript, Python, and npm packages for advanced AI workflows
> - **Leverage What Already Exists**: 1500+ integrations and 9,000+ workflow [templates](https://n8n.io/workflows) to connect AI with your existing systems
>
> ## Quick Start
> Try n8n instantly with our install script (requires Docker):
> ```sh
> curl -fsSL https://get.n8n.io | sh
> ```
> Or deploy manually with Docker: …
> Access the editor at http://localhost:5678
>
> ## Resources
> - 📚 Documentation…
> - 🔧 1500+ Integrations…

**为什么有效**：能力条目每条都有可核对的量或具体动作；两种安装方式有主次（脚本优先，手动 Docker 兜底）；最后一句告诉读者成功是什么样。Resources 把最常用的五个入口做成带图标的清单。

**怎么仿**
- 「Key Capabilities / What you get」控制在 4–6 条，每条至少一个具体名词或数字。
- Quick start 必须写清：前置条件、复制哪条命令、成功后打开什么地址/看到什么。
- 资源区按用途分组，别把 20 个链接堆成链接墙。

## 8. Transformers：标题用任务，而不是功能名词

**原文摘录**（[huggingface/transformers](https://github.com/huggingface/transformers)）

> ## Try a model
> ## Set up your coding agent
> ## Run inference
> ## Serve models
> ## Train models
> ## Use less memory and run faster
> ## Add or change a model

**为什么有效**：每个小节标题都是读者想完成的事（试模型、跑推理、部署服务、训练、省显存），读者按任务跳转；名词型功能表做不到这一点。顶部同时有明暗 logo、CI/文档/版本徽章和一长排翻译链接。

**怎么仿**
- 把「Features: Inference / Training / Serving」改写成动词短语。
- 每个任务小节只给最小可运行片段 + 深入文档链接；不要把所有 API 搬进 README。
- 多语言版本很多时用紧凑语言栏，避免十几行各占一行。

## 9. DeepSeek Harness：状态预警 + 命令 + 默认结果

**原文摘录**（[deepseek-ai/deepseek-harness](https://github.com/deepseek-ai/deepseek-harness)）

> DeepSeek Harness (`dsh`) is an open-source agent harness developed by [DeepSeek AI](https://deepseek.com).
>
> ## Developer preview
> DeepSeek Harness is in _developer preview_ and iterating rapidly. **THERE WILL BE COMPATIBILITY-BREAKING CHANGES.**
> Review the safety notice before running the project.
>
> ## Run
> Install `Node.js`, then run:
> ```sh
> npx @deepseek-ai/dsh web
> ```
> The command starts the Web UI at `http://127.0.0.1:3080` by default…

**为什么有效**：项目还处于开发预览期，就明确告诉读者会破坏兼容、先读安全提示；这不是减分项，而是尊重读者时间。运行节只有一条路径，并解释命令的结果、参数、SSH 下的差异。

**怎么仿**
- 有预览/试验性质、已知风险、废弃计划时，写在小标题或 alert 里并放在靠前位置。
- 命令后紧跟一句「它会做什么、默认地址/文件/输出是什么、常见环境下有何不同」。
- 把源码运行、贡献流程放到后面的独立小节，并链接 docs。

## 10. mattpocock/skills：先亮观点，再给 30 秒安装

**原文摘录**（[mattpocock/skills](https://github.com/mattpocock/skills)）

> My agent skills that I use every day to do real engineering - not vibe coding.
>
> Developing real applications is hard. Approaches like GSD, BMAD, and Spec-Kit try to help by owning the process. But while doing so, they take away your control…
>
> ## Installation (30-second setup)
> Pick one per agent, because installing both gives you every skill twice.
> ### 1. Get the skills
> <details><summary><strong>Claude Code</strong></summary>
> ```bash
> claude plugin install mattpocock-skills@claude-plugins-official
> ```

**为什么有效**：个人/观点型项目先用第一人称说清「为什么做、和谁不同」，建立信任；然后承认代价（装两个会重复）并用折叠块让每个 agent 的用户只看到自己的命令。标题里的「30-second setup」降低了动手门槛。

**怎么仿**
- 观点型 README 允许有立场：`I built {X} because {problem with status quo}.` 但后面必须跟上可验证的事实和能力。
- 多平台安装用 `<details>` 折叠，每个平台一段命令；提醒互斥关系与前置条件。
- 适合加「What's inside」「The workflow」来展示你实际怎么用，比抽象架构图更可信。

## 11. build-your-own-x：一句钩子 + 一句解释 + 分类目录

**原文摘录**（[codecrafters-io/build-your-own-x](https://github.com/codecrafters-io/build-your-own-x)）

> ## Build your own &lt;insert-technology-here&gt;
>
> This repository is a compilation of well-written, step-by-step guides for re-creating our favorite technologies from scratch.
>
> > *What I cannot create, I do not understand — Richard Feynman.*
>
> * [3D Renderer](#build-your-own-3d-renderer)
> * [AI Model](#build-your-own-ai-model)
> * [BitTorrent Client](#build-your-own-bittorrent-client)
> …（三十个分类锚点）

**为什么有效**：标题本身就是一个可套用的钩子；第二句说明这是什么清单、适合谁；引用句给清单一个理念。接着是完整分类目录，读者可以立刻跳到自己的技术，而不是先读一段愿景。

**怎么仿**
- 资源清单第一屏最多三样：钩子标题、一句话说明（内容 + 适合谁 + 怎么用）、目录或搜索入口。
- 分类名用读者会搜的词；条目用「链接 + 一句它是什么/为什么值得看」，不要只堆裸链接。
- 贡献规则、翻译、许可放后面单独成节。

## 12. free-programming-books：社区清单把「怎么用、怎么贡献」写明白

**原文摘录**（[EbookFoundation/free-programming-books](https://github.com/EbookFoundation/free-programming-books)）

> # List of Free Learning Resources In Many Languages
>
> Search the list at https://ebookfoundation.github.io/free-programming-books-search/ …
>
> ## Intro
> This list was originally a clone of StackOverflow - List of Freely Available Programming Books…
>
> ## How To Contribute
> ## How To Share
> ## Resources
> ## Translations
> ## License

**为什么有效**：体量巨大的清单在顶部直接给搜索入口和统计徽章；Intro 交代来历与维护者，建立可信度；贡献、分享、翻译分开写，降低参与门槛。清单本体按语言/主题组织在 `books/` 等文件里，README 只当门面。

**怎么仿**
- 清单超过几百条时，README 只保留搜索/入口、使用说明、贡献规则和顶层目录，明细拆到子文件。
- 写清收录标准（例如「免费」「可访问」「非盗版」）与更新频率（HelloGitHub 就写明「每月 28 号」更新）。
- 翻译版本列表放在顶部或专门的 Translations 小节，保持互链。

## 13. Next.js / shadcn/ui：成熟项目的 README 是导航页

**原文摘录**（[vercel/next.js](https://github.com/vercel/next.js)、[shadcn-ui/ui](https://github.com/shadcn-ui/ui)）

> ## Getting Started
> Used by some of the world's largest companies, Next.js enables you to create full-stack web applications…
> - Visit our Learn Next.js course to get started…
>
> ## Documentation
> Visit https://nextjs.org/docs to view the full documentation.
>
> ## Community
> ## Contributing
> ## Security

shadcn/ui 更短：一句定位（A set of beautifully designed components that you can customize, extend, and build on…）+ 一张 hero 图 + Documentation / Contributing / License 三节。

**为什么有效**：当官网/文档站已经成熟，README 的任务是把你送到正确的入口，而不是重复教程。两者都只保留最具行动性的几条链接和一句价值主张。正文短不等于信息少，而是把篇幅留给文档站。

**怎么仿**
- 库/框架若已有独立文档站：一句定位 + 安装/最小示例（或文档入口）+ 3–5 个链接即可。
- 不要复制会过时的 API 文档；放「官方文档、学习路径、示例、讨论区」。
- 贡献部分写清先读贡献指南、good first issues 在哪；安全漏洞走私下披露渠道。

## 14. Vue 2：把 EOL 说在最前面

**原文摘录**（[vuejs/vue](https://github.com/vuejs/vue)）

> Vue 2 has reached End of Life on December 31st, 2023. It no longer receives new features, updates, or fixes. However, it is still available on all existing distribution channels…
>
> ## Sponsors
> ## Introduction
> ## Ecosystem
> ## Documentation
> ## Questions
> ## Issues
> ## Changelog
> ## Stay In Touch
> ## Contribution
> ## License

**为什么有效**：读者点进来最该知道的是「这个版本已经停了」，README 第一段就直说，并指出仍可用、去哪升级。它没有假装项目还在活跃维护。其余章节保持项目原有的稳定结构。

**怎么仿**
- 已停止维护、迁移到新版本、仅安全修复、实验性或仅支持特定平台时，第一屏用一段直白说明替代营销语。
- 给出替代品/升级路径和日期；别把关键状态只写在 Release Notes。
- 许可、贡献、社区等常规收尾照常保留。

## 15. MarkItDown / ComfyUI / mattpocock-skills：把限制、依赖和代价说清楚

**原文摘录**（[microsoft/markitdown](https://github.com/microsoft/markitdown)、[Comfy-Org/ComfyUI](https://github.com/Comfy-Org/ComfyUI)、[mattpocock/skills](https://github.com/mattpocock/skills)）

> NOTE: Image captioning and speech transcription rely on web-hosted services.
>
> Runs fully offline: core does not download anything unless you request it.
>
> Pick one per agent, because installing both gives you every skill twice.

**为什么有效**：三句话都在说「限制 / 依赖 / 代价」，而不是卖点：哪些能力要联网、默认是不是离线、装两个会怎样。用词是日常英语（web-hosted services、download、install），读者一眼就知道自己要付出什么成本、会不会白折腾。把边界写清楚不会赶走用户，反而减少误用和失望——这几个都是各自领域的高星项目。

**怎么仿**
- 在能力列表之后写 2–4 条「不能做什么 / 对谁不合适 / 需要什么 / 已知限制」，只写影响读者决策的真限制，不写法律免责长文。
- 用具体名词和数字：`Requires Node.js ≥ 22`、`仅支持 Linux`、`本地运行，不联网`、`图片说明依赖在线服务`。
- 对谁不合适可以直接写：「If you need {X}, this is not the right tool.」——帮读者尽早离开，是尊重不是减分。
- 计划中的功能标「计划中 / planned」，不要混进已支持列表；不要用「强大到没有边界」这种反话。
- 整段用日常词。能用「图片转文字」就不写「多模态视觉表征」；非用不可的术语，第一次出现时用一句人话解释。

## 16. HTML 概念实验室（goolw374-arch/html-concept-labs）：把链接做成阅读导航

**原文摘录**（[goolw374-arch/html-concept-labs](https://github.com/goolw374-arch/html-concept-labs)，README.md）

> [在线体验](https://goolw374-arch.github.io/html-concept-labs/) · [愿景](#愿景知识共享推动知识共产) · [使用方式](#使用方式) · [更多](#more)
>
> [→ 为什么做这个项目：四个「没画面」的困惑与三点信念](https://github.com/goolw374-arch/html-concept-labs/blob/main/docs/zh/about.md)
>
> ## 更多内容
> - 📖 **[这是什么](https://github.com/goolw374-arch/html-concept-labs/blob/main/docs/zh/about.md)** — 为什么做这个项目：四个「没画面」的困惑与三点信念
> - 💡 **[概念愿望单](https://github.com/goolw374-arch/html-concept-labs/blob/main/docs/zh/wishlist.md)** — 任何领域的概念都可以认领或补充
> - ❓ **[常见问题](https://github.com/goolw374-arch/html-concept-labs/blob/main/docs/zh/faq.md)** — 不会前端能做吗、必须用 three.js 吗、能放进课堂吗……

（README 顶部还用徽章把「在线体验」「PRs Welcome」「Any Field」「Single File」「License」分别链接到在线 demo、CONTRIBUTING.md、wishlist、贡献自检清单与 LICENSE。）

**为什么有效**：这份 README 只有约 67 行，却有 24 个非徽章链接、18 个不同目标（按 Markdown 链接统计，不含图片地址）。读者不用通读全文：想直接玩 → 顶部「在线体验」；想知道为什么做 → 定位句下面的「→ 为什么做这个项目」；想参与 → 徽章或末尾「参与共建」；想找 FAQ、结构、许可证 → 「更多内容」逐条带说明的索引。链接文字本身就是目录：「当前收录与仓库结构」「概念愿望单」「贡献者与致谢」，而不是「点击这里」。徽章不是装饰，而是通往在线 demo、贡献指南、wishlist 和自检清单的按钮；末尾索引每项都是「图标 + 加粗链接标题 + 一句里面有什么」，读者一眼知道该不该点。同时，「使用方式」用大白话写清在线与本地运行、哪些实验离线、哪些要联网加载 three.js，既给了入口也给了边界。

**怎么仿**
- 画一张「读者想去哪」的清单：在线体验、为什么做、怎么用、结构/目录、参与贡献、愿望单/计划、FAQ、许可证、致谢。每一项在正文或末尾索引里至少有一个入口。
- 在每个段落的「想了解更多」处放上下文链接（`[→ 说明文字](doc.md)`）；结尾再给一个「更多内容 / Learn more」索引，用「图标 + **链接标题** + 一句概述」。
- 徽章指向真正有用的页面（demo、CONTRIBUTING、wishlist、许可证），不要只做 shields 徽章摆一排。
- 链到最精确的文件或锚点（`CONTRIBUTING.md#checklist`、`CONTRIBUTING.md#credits`、`docs/zh/faq.md`）；站内用相对路径。
- 链接多不等于乱堆：每个链接都对应一个真实目的地和一句说明，不重复刷同一个链接，不用空泛的「点击这里」「详情」。
- 多语言版本保持同一张链接地图：中文链到中文文档，英文链到英文文档；数量、位置、结构对齐。
