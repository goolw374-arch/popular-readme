[中文](README.md) | [English](README.en.md)

# popular-readme

**把 GitHub 高星仓库的 README 写法，变成 Agent 能直接执行的 skill。**

[![CI](https://github.com/goolw374-arch/popular-readme/actions/workflows/check.yml/badge.svg)](https://github.com/goolw374-arch/popular-readme/actions/workflows/check.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-2ea44f?style=flat-square)](LICENSE)
[![Python 3.8+](https://img.shields.io/badge/Python-3.8%2B-3776AB?style=flat-square&logo=python&logoColor=white)](https://www.python.org/)
[![Agent Skill](https://img.shields.io/badge/Agent%20Skill-SKILL.md-6f42c1?style=flat-square)](SKILL.md)

<img src="assets/banner.svg" alt="popular-readme：把 49 个高星仓库的 README 写法压成可执行的 Agent skill" width="100%">

[它能做什么](#what-it-does) · [快速开始](#quickstart) · [使用示例](#usage) · [边界与限制](#limits) · [更多内容](#learn-more)

`popular-readme` 是一个给 AI coding agent 用的 README 写作 skill：先读仓库取证，再写第一屏、能力与边界、语气、快捷链接和中英同步，最后用脚本做机械自检。它来自对 49 个高星 GitHub 仓库 README 的抽样分析，并把结论压成 8 步流程、5 类骨架和 16 个真实范例。

[→ 先看主线规则：SKILL.md](SKILL.md) · [→ 看 16 个范例的拆解](references/patterns.md)

<a id="what-it-does"></a>

## 它能做什么

- **8 步写作流程**：取证 → 第一屏 → 选原型 → 逐节写法 → 能力与边界 → 语气与链接 → 中英同步 → 自检交付，每一步都有可照做的规则和反例。
- **5 类 README 骨架**：库 / 框架 / SDK、应用 / 自托管 / CLI、清单 / 学习资源 / Awesome、观点型 / Agent skills、成熟基础设施 / 大型平台，复制后按项目删改。
- **把边界和语气写进去**：要求写清做不到什么、不适合谁、需要什么条件；说人话，不堆架构长文、复杂术语和营销腔。
- **链接即导航**：每个「想了解更多」的钩子都有上下文链接，徽章也是快捷入口，结尾给带说明的「更多内容」索引。
- **英文版强制同步**：默认中文 + 英文两份 README，顶部语言切换互链；标题层级、代码块、版本号、数字与链接地图两边对齐。
- **可执行的机械体检**：`scripts/readme_audit.py` 检查代码围栏、相对链接 / 图片、占位符、徽章数量、空泛词与居高临下口吻、能力边界、链接数量，还会自动配对中英文检查标题层级、代码块和语言切换。

[→ 五类原型怎么选？看骨架与示例](references/templates.md)

<a id="quickstart"></a>

## 快速开始

需要一个会加载 `SKILL.md` 的 Agent Skills 环境（例如 DeepSeek Harness）；跑体检脚本另需 Python 3.8+。没有第三方依赖。

**macOS / Linux / WSL**

```bash
git clone https://github.com/goolw374-arch/popular-readme.git ~/.agents/skills/popular-readme
```

**Windows PowerShell**

```powershell
git clone https://github.com/goolw374-arch/popular-readme.git "$HOME\.agents\skills\popular-readme"
```

其他 agent：把仓库放进它识别的 skills 目录即可；DeepSeek Harness 也可以放在 `~/.dsh/skills/popular-readme`。装好后直接对 agent 说：

`用 popular-readme 给这个仓库写一份 README，并同步英文版。`

[→ 对照交付前检查表，确认 README 可以交付](references/checklist.md)

<a id="usage"></a>

## 使用示例

不用记命令，直接用自然语言告诉 agent：

- **写新 README**：`用 popular-readme 给这个仓库写一份 README，并同步英文版。`
- **改写旧 README**：`用 popular-readme 优化 README：保留真实信息，删掉术语墙，补上限制和链接。`
- **补双语版本**：`更新 README.en.md，让它和 README.md 的标题、代码块和链接保持同步。`
- **只体检不改稿**：`运行 scripts/readme_audit.py，检查 README.md 和 README.en.md。`

也可以自己运行机械体检：

```bash
python scripts/readme_audit.py README.md
```

它会自动发现同目录的 `README.en.md` 并一起检查。本仓库 README 的自检结果（最后一行）：

```text
结果: 0 个错误, 0 个警告, 0 条提示
```

<a id="limits"></a>

## 边界与限制

- **它不替你读仓库**：真实命令、截图、版本号、许可证要先从仓库或你这里拿到；没有素材时会留 `[TODO]` 或先提问，不会编造卖点。
- **脚本只查机械项**：退出码 0 不代表写得好；术语是否劝退、边界是否真实、链接是否指向读者想要的内容，仍要按 [检查表](references/checklist.md) 人工判断。
- **不是一键营销文案生成器**：它面向 GitHub 项目 README，不替代官网、完整文档、博客或论文写作；不会为了吸引人而夸大或隐瞒限制。
- **样本有偏**：规则来自 2026-12-22 抓取的 49 个头部仓库（127,871–570,491 star，按类型目的性抽样，并非随机抽样）；star 数和 README 都会变化，详见 [调研记录与局限](references/research.md)。
- **目前只硬性要求中英双语**：`SKILL.md` 是中文主文件，`SKILL.en.md` 是等价英文版；其他语言可以按同样规则扩展，但没有内置完整骨架。
- **不适合谁**：不提供项目事实、只想一键生成漂亮空话的人；以及需要自动翻译 20 种以上语言的团队。
- **需要什么**：加载 Agent Skills 的环境；运行体检脚本需要 Python 3.8+；克隆需要 Git。

<a id="learn-more"></a>

## 更多内容

- 📖 **[SKILL.md](SKILL.md)** — 主线规则：8 步流程、第一屏、原型选择、逐节写法、边界、语气、链接与双语同步。
- 🌍 **[SKILL.en.md](SKILL.en.md)** — 与主文件同构的英文版本。
- 🧩 **[16 个真实 README 拆解](references/patterns.md)** · [English](references/patterns.en.md) — 原文摘录、为什么有效、怎么仿；包含 React、OpenClaw、n8n 与 HTML 概念实验室。
- 🏗️ **[五类 README 骨架](references/templates.md)** · [English](references/templates.en.md) — 可直接填用的模板，含限制小节与 Learn more 索引。
- ✅ **[交付前检查表](references/checklist.md)** · [English](references/checklist.en.md) — 事实、第一屏、边界、格式、链接、语气与双语同步逐项打勾。
- 🔬 **[调研记录](references/research.md)** · [English](references/research.en.md) — 49 个样本的统计、定性结论、复现命令与局限。
- 🩺 **[readme_audit.py](scripts/readme_audit.py)** — 机械体检脚本，只用 Python 标准库，零第三方依赖。
- ⚖️ **[MIT License](LICENSE)** — 可自由使用、修改与分发，请保留版权与许可声明。

<a id="contributing"></a>

## 参与贡献

有问题、想法或使用反馈，欢迎到 [GitHub Discussions](https://github.com/goolw374-arch/popular-readme/discussions) 发帖；确认是 bug 或具体改进再提 [Issue](https://github.com/goolw374-arch/popular-readme/issues) 或 [PR](https://github.com/goolw374-arch/popular-readme/pulls)。欢迎补充新的高星样本、修正过时数据、改进检查规则或英文翻译。改动任一中 / 英文文档时请同步另一份，并运行：

```bash
python scripts/readme_audit.py SKILL.md
```

CI 也会在每次 push 时检查 README 与 skill 文档（见 [workflow](.github/workflows/check.yml)）。

## 许可

采用 [MIT License](LICENSE)。© 2026 popular-readme contributors。
