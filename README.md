[中文](README.md) | [English](README.en.md)

# popular-readme

**教你的 coding agent 写出像高星项目那样的 README。**

[![CI](https://github.com/goolw374-arch/popular-readme/actions/workflows/check.yml/badge.svg)](https://github.com/goolw374-arch/popular-readme/actions/workflows/check.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-2ea44f?style=flat-square)](LICENSE)
[![Python 3.8+](https://img.shields.io/badge/Python-3.8%2B-3776AB?style=flat-square&logo=python&logoColor=white)](https://www.python.org/)
[![Agent Skill](https://img.shields.io/badge/Agent%20Skill-SKILL.md-6f42c1?style=flat-square)](SKILL.md)

<img src="assets/banner.svg" alt="popular-readme：从 49 个高星仓库的 README 整理出的写作 skill" width="100%">

[它能做什么](#what-it-does) · [去 AI 味](#humanizer) · [快速开始](#quickstart) · [使用示例](#usage) · [边界与限制](#limits) · [更多内容](#learn-more)

`popular-readme` 是一个给 coding agent 用的 README 写作 skill。先让它读你的仓库，再动笔：开头讲清这是什么，正文写清能做什么、不能做什么，把想继续看的东西都放到顺手能点的链接里，最后中文、英文两份一起改好。

写法是从 49 个高星 GitHub 仓库的 README 里翻出来的，另外附了 16 个可以照着学的真实例子。

[→ 它平时怎么做事、有哪些规矩，看 SKILL.md](SKILL.md) · [→ 想先看别人怎么写，翻翻 16 个例子](references/patterns.md)

<a id="what-it-does"></a>

## 它能做什么

- 动笔前先翻仓库：安装命令、运行版本、示例输出、截图、许可证，都从仓库里找。找不到就来问你，不靠编。
- 先把开头写好。头几行说清这是什么、给谁用、怎么跑起来。有截图就先放截图，别让人翻半天还不知道它干嘛。
- 按项目挑写法。写库、写桌面应用、整理资源清单、给 agent 写技能包，或者维护一个很大的老项目，都有现成的骨架可以照着改。
- 写清不能做什么。哪些人不合适、跑起来要装什么、现在有哪些坑，能写在前面就别藏到最后。
- 正文里多放能点的链接。哪句话让你想多看一眼，旁边就给个入口；文末再列一排「接下来可以看什么」。
- 中文写完，英文也一起改。两份对着来，标题、代码、数字和链接别一边新一边旧。
- 交付前跑一下 `scripts/readme_audit.py`。死链、没删的 `TODO`、堆得太多的空话、中英文代码对不上，它能挑出来；它看不出的毛病，还得自己读一遍。

[→ 五类骨架长什么样，直接看模板](references/templates.md)

<a id="humanizer"></a>

## 怕还有 AI 味？再顺一遍

这个 skill 教 agent 把话写清楚。可句子有时候还是太齐、太像模板，读着一股机器味。可以再配一个专门改文风的 skill，最后顺一遍：

- 中文稿用 [Humanizer-zh](https://github.com/op7418/Humanizer-zh)：改套话、翻译腔和硬凑的排比，事实和数字不动。
- 英文稿用 [humanizer](https://github.com/blader/humanizer)：英文原版，规则差不多，按英文的说话习惯改。
- 两个都是 MIT 许可。它们只改表达，不改命令、数字和链接；不判断作者是谁，也不保证能通过任何 AI 检测器。

装到 agent 会读取的 skills 目录（DeepSeek Harness 可以用 `~/.agents/skills`，已经装过就跳过）：

```bash
git clone --depth 1 https://github.com/op7418/Humanizer-zh.git ~/.agents/skills/humanizer-zh
git clone --depth 1 https://github.com/blader/humanizer.git ~/.agents/skills/humanizer
```

写完初稿，在同一轮对话里让 agent 加载 `humanizer-zh` 顺中文版、`humanizer` 顺英文版，不用另开窗口。顺序是 `popular-readme` 先定结构和事实，两个 humanizer 接力改表达，最后再跑一次 `scripts/readme_audit.py` 检查中英文两份。它们是先后接手，不会同时改同一份稿子。这份 README 自己也走过这一遍。

<a id="quickstart"></a>

## 快速开始

把仓库放进 agent 会读取的 skills 目录。下面以 DeepSeek Harness 的 `~/.agents/skills` 为例；别的 agent 换成自己的目录就行。跑体检脚本还要有 Python 3.8+，没有别的依赖。

**macOS / Linux / WSL**

```bash
git clone https://github.com/goolw374-arch/popular-readme.git ~/.agents/skills/popular-readme
```

**Windows PowerShell**

```powershell
git clone https://github.com/goolw374-arch/popular-readme.git "$HOME\.agents\skills\popular-readme"
```

放好后直接跟 agent 说：

`用 popular-readme 给这个仓库写一份 README，并同步英文版。`

[→ 交付前想自己过一遍？照检查表打勾](references/checklist.md)

<a id="usage"></a>

## 使用示例

不用记命令，跟 agent 说一声就行：

- **第一次写**：`用 popular-readme 给这个仓库写一份 README，并同步英文版。`
- **连同去 AI 味一起做**：`用 popular-readme 给这个仓库写中英 README；定稿前加载 humanizer-zh 顺中文稿、humanizer 顺英文稿，只改表达，不动事实、命令和链接。`
- **改旧稿**：`用 popular-readme 优化 README：保留真实信息，删掉术语墙，补上限制和链接。`
- **只补英文**：`更新 README.en.md，让它和 README.md 的标题、代码块和链接保持同步。`
- **只看检查结果**：`运行 scripts/readme_audit.py，检查 README.md 和 README.en.md。`

想自己跑检查也可以：

```bash
python scripts/readme_audit.py README.md
```

它会顺便找到同目录的 `README.en.md`，把两边放在一起对。下面是对这份 README 的实际检查结果，最后一行：

```text
结果: 0 个错误, 0 个警告, 0 条提示
```

<a id="limits"></a>

## 边界与限制

- 它不会替你读仓库。真实的命令、截图、版本和许可证，得从仓库里找，或者你来提供。什么都没有的时候，它会先问你，不会编。
- 体检脚本只看能机械检查的东西。它说「没问题」，不代表这份 README 已经好读。有没有黑话、语气是不是端着、链接是不是读者想点的，还得你自己看 [检查表](references/checklist.md)。
- 它不是营销文案生成器。写 GitHub 项目 README 可以，官网、完整文档、博客和论文不归它管，也不会为了好听就藏掉限制。
- 里面的经验主要来自 49 个高星仓库，样本偏头部，而且是按类型挑的，不是随机抽查。抓取时间是 2026-12-22，star 和 README 都会变。细节和偏差都写在 [调研记录](references/research.md)。
- 中英文是现在要求同步的两种语言。主文件 `SKILL.md` 是中文，`SKILL.en.md` 是英文版。别的语言可以照着来，但没有现成的完整骨架。
- 如果你只想要一键生成的漂亮空话，或者要自动翻成二十多种语言，它不适合你。
- 需要什么：能读取 `SKILL.md` 的 agent 环境；跑体检脚本要 Python 3.8+；克隆仓库要 Git。

<a id="learn-more"></a>

## 更多内容

- 📖 **[SKILL.md](SKILL.md)** — 它平时怎么做事、守哪些规矩，看这一份。
- 🌍 **[SKILL.en.md](SKILL.en.md)** — 同样的内容，英文版。
- 🧩 **[16 个真实 README 拆解](references/patterns.md)** · [English](references/patterns.en.md) — 原文摘录、为什么有效、怎么仿；里面有 React、OpenClaw、n8n 和 HTML 概念实验室。
- 🏗️ **[五类 README 模板](references/templates.md)** · [English](references/templates.en.md) — 复制就能填的骨架，限制小节和「更多内容」索引已经留好。
- ✅ **[交付前检查表](references/checklist.md)** · [English](references/checklist.en.md) — 从事实、开头、边界到语气、链接和双语同步，一条条打勾。
- 🔬 **[调研记录](references/research.md)** · [English](references/research.en.md) — 49 个样本的统计、结论、复现命令和局限。
- 🩺 **[readme_audit.py](scripts/readme_audit.py)** — 体检脚本，只用 Python 标准库，不用装别的。
- ⚖️ **[MIT License](LICENSE)** — 随便用、随便改、随便发，保留版权和许可声明就行。

<a id="contributing"></a>

## 参与贡献

有想法、遇到问题，或者用着不顺手，都可以到 [GitHub Discussions](https://github.com/goolw374-arch/popular-readme/discussions) 聊聊。确定是 bug 或者想好怎么改了，再提 [Issue](https://github.com/goolw374-arch/popular-readme/issues) 或 [PR](https://github.com/goolw374-arch/popular-readme/pulls)。补充新的高星样本、更正过时的数据、改进检查规则或者英文翻译，都欢迎。

改中文或英文文档时，记得两份一起改，再跑一遍：

```bash
python scripts/readme_audit.py SKILL.md
```

每次 push 之后，CI 也会照着 [workflow](.github/workflows/check.yml) 检查 README 和技能文档。

## 许可

采用 [MIT License](LICENSE)。© 2026 popular-readme contributors。
