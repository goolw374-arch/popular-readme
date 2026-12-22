# 调研记录：高星 GitHub 仓库的 README 怎么写

[中文](research.md) | [English](research.en.md)

- **抓取日期**：2026-12-22（Asia/Shanghai）
- **样本**：49 个高星公开仓库的默认分支 README，合计约 1.7 MB
- **用途**：为 `popular-readme` skill 的规则提供依据。star 数与 README 内容都会变化，这里记录的是当天快照。

## 怎么取样的

1. 用 GitHub 搜索按 star 降序取 `stars:>30000` 的前 100 个仓库（`gh search repos --stars='>30000' --sort=stars --order=desc --limit 100`）。
2. 从这 100 个里按类型做了**目的性抽样**，共 49 个：学习/清单类、AI/Agent 类、框架/库类、应用/CLI 类、成熟基础设施类。star 范围 127,871–570,491。
3. 用 GitHub API 取每个仓库默认分支的 README 原文（`gh api -H "Accept: application/vnd.github.raw" repos/{owner}/{repo}/readme`）。
4. 用脚本统计行数、标题、徽章、代码块、目录等 Markdown 结构，再人工通读各类型代表作的第一屏与章节写法。

**这不是随机样本**：先取头部 100 个再按类型挑选；头部被学习清单类仓库占据较多，故另补了框架、应用、基础设施类。统计数字只用于看趋势，不能当成「所有高星仓库都这样」的定律。

## 结构统计（n=49）

| 指标 | 结果 | 对写 README 的含义 |
| --- | --- | --- |
| 行数 | 中位数 170 行；27/49（55%）< 200 行；13/49（27%）< 100 行；11/49（22%）> 500 行 | 短不是问题。超过 500 行的主要是清单/教程/本身就是主文档的 README（如 public-apis、yt-dlp、system-design-primer、coding-interview-university） |
| 开头徽章 | 18/49（约 37%）在开头 25 行内有 ≥1 个徽章；31/49（约 63%）没有 | 徽章是可选件，不是高星密码。要放就放有信息量、可点击的 |
| 代码块 | 32/49（65%）至少有 1 个代码块；30/49 含 shell 类代码块；19/49 有 ≥3 个；有代码块的 README 中，首个代码块出现在中位第 45 个非空行附近 | 安装/调用示例通常很早出现；库类可以只给最小示例，其余链到文档 |
| 目录 | 10/49（约 20%）有显式目录与锚点 | 只有长文/章节多时才需要目录 |
| Emoji | 15/49（约 31%）用到 emoji | 可用可不用；功能列表里做视觉引导是常见用法，但六成多没用 |
| 表格 | 15/49（约 31%）含表格 | 多为清单条目、平台矩阵、配置项或版本对比；普通叙述不用表格 |
| 截图/GIF | 应用与消费级项目普遍在顶部放截图/hero 图/GIF（如 OpenClaw、Open WebUI、Excalidraw、ComfyUI、Ollama、Dify、n8n、HelloGitHub、hello-algo）；4 个样本直接嵌了 GIF | 有界面的产品，视觉证据几乎总是出现在第一屏 |
| 翻译切换 | 多语言项目在顶部放语言栏或单独一行（Open WebUI、Dify、Transformers、DeepSeek Harness、HelloGitHub 等） | 国际化项目应照做；只维护一种语言就别摆空的语言链接 |

> 统计口径：行数含空行；徽章只统计开头 H1 附近 25 行内的图片链接；代码块按围栏 ``` 计。HTML 标题、Setext 标题（`===`/`---`）与 HTML `<img>` 徽章会导致标题/徽章统计偏低，因此正文只使用粗粒度、人工复核过的结论。媒体图片数因混入头像与徽章未纳入定量结论。

## 定性结论

1. **类型决定结构，而不是一套模板通吃。** React/Next.js/shadcn 的 README 是导航页；OpenClaw/n8n/Ollama 的第一屏是产品落地页；build-your-own-x/free-programming-books 的第一屏是清单使用说明；mattpocock/skills 先讲作者立场。对应五类骨架见 `templates.md`。
2. **第一屏先回答「是什么 + 为谁 + 看到/跑到什么」。** 高星项目的第一句几乎都是可核对的名词句或收益句，极少用「强大、领先、下一代」。应用类往往在标题下紧跟截图或演示 GIF 和一条安装命令。
3. **功能写得像功能，不像形容词。** Excalidraw 写「Ctrl/Cmd+arrow keys add the next node」，n8n 写「1500+ integrations and 9,000+ workflow templates」，ComfyUI 写「as low as 4GB vram + 8GB ram」。没有细节的条目通常可以删。
4. **安装命令前置、可复制、能预期结果。** DeepSeek Harness 在 `npx @deepseek-ai/dsh web` 后立刻说明默认打开 `http://127.0.0.1:3080`；n8n 说完 Docker 命令马上写「Access the editor at http://localhost:5678」；OpenClaw 把 bash 与 PowerShell 分块；Ollama 按 macOS/Windows/Linux/Docker 分节。
5. **诚实是常见做法。** DeepSeek Harness 把 developer preview 与破坏性变更警告放在前面；Vue 2 第一段就是 EOL；MarkItDown 用 `[!IMPORTANT]` 提示 I/O 权限安全；OpenClaw 明说每日更新检查与遥测。这些都没有妨碍它们成为高星项目。
6. **文档归文档，README 给入口。** React、Next.js、shadcn/ui、Transformers 的 README 不做完整手册，而是按学习路径/任务组织链接。长尾里 README 特别长的，要么本身是内容产品（清单/教程），要么 README 就是主文档（yt-dlp 的选项列表）。
7. **观点型项目允许多一点人味。** mattpocock/skills 用第一人称说「not vibe coding」，先建立立场再给 30 秒安装；但安装命令、折叠分平台、更新方式仍然清楚具体。
8. **社区与许可收尾是惯例。** 大多数样本在末尾有 Contributing / Community / License 中的一至三节；成熟项目（Next.js）还会单独写安全披露方式。
9. **边界与说人话同样是高星项目的常见做法。** MarkItDown 在支持列表后注明图片说明与语音转写依赖在线服务；ComfyUI 写明核心完全离线、付费 API 节点需要显式开启；mattpocock/skills 提醒同一 agent 装两个会重复；Vue 2 与 DeepSeek Harness 把 EOL / 预览警告放在开头。这些句子短、具体、用日常词，没有堆抽象术语，也没有居高临下的「这很简单」。这是人工挑出的正面例子，并非所有样本都写得一样好；相关规则来自这些做法与用户体验考量，不是「高星仓库全都这样」的统计结论。
10. **补充案例（不计入 49 个样本的统计）：你的 HTML 概念实验室 README 是「链接即导航」的示范。** 约 67 行的 README 里有 24 个非徽章链接、18 个不同目标：顶部一行导航（在线体验 · 愿景 · 使用方式 · 更多）、段尾「→ …」上下文链接、把徽章变成在线 demo / CONTRIBUTING / wishlist / 自检清单 / LICENSE 的快捷入口，以及末尾「更多内容」8 项带图标的说明性索引。链接文字本身说明目的地，读者不必通读全文就能跳到想看的文档。案例来自用户提供、公开展示的 [goolw374-arch/html-concept-labs](https://github.com/goolw374-arch/html-concept-labs) README（抓取于 2026-12-22）。

## 样本清单（star 数为 2026-12-22 抓取值）

| 仓库 | Stars | 主要语言 |
| --- | ---: | --- |
| [codecrafters-io/build-your-own-x](https://github.com/codecrafters-io/build-your-own-x) | 570,491 | Markdown |
| [sindresorhus/awesome](https://github.com/sindresorhus/awesome) | 556,681 | - |
| [public-apis/public-apis](https://github.com/public-apis/public-apis) | 505,891 | Python |
| [freeCodeCamp/freeCodeCamp](https://github.com/freeCodeCamp/freeCodeCamp) | 460,488 | TypeScript |
| [EbookFoundation/free-programming-books](https://github.com/EbookFoundation/free-programming-books) | 404,159 | Python |
| [openclaw/openclaw](https://github.com/openclaw/openclaw) | 396,613 | TypeScript |
| [donnemartin/system-design-primer](https://github.com/donnemartin/system-design-primer) | 381,096 | Python |
| [nilbuild/developer-roadmap](https://github.com/nilbuild/developer-roadmap) | 374,322 | TypeScript |
| [jwasham/coding-interview-university](https://github.com/jwasham/coding-interview-university) | 365,985 | - |
| [mattpocock/skills](https://github.com/mattpocock/skills) | 355,091 | Shell |
| [obra/superpowers](https://github.com/obra/superpowers) | 342,114 | Shell |
| [affaan-m/ECC](https://github.com/affaan-m/ECC) | 326,592 | JavaScript |
| [deepseek-ai/deepseek-harness](https://github.com/deepseek-ai/deepseek-harness) | 298,642 | TypeScript |
| [practical-tutorials/project-based-learning](https://github.com/practical-tutorials/project-based-learning) | 292,029 | Python |
| [NousResearch/hermes-agent](https://github.com/NousResearch/hermes-agent) | 275,368 | Python |
| [torvalds/linux](https://github.com/torvalds/linux) | 257,577 | C |
| [react/react](https://github.com/react/react) | 251,567 | JavaScript |
| [anomalyco/opencode](https://github.com/anomalyco/opencode) | 235,249 | Rust |
| [TheAlgorithms/Python](https://github.com/TheAlgorithms/Python) | 226,928 | Python |
| [firecrawl/firecrawl](https://github.com/firecrawl/firecrawl) | 222,907 | TypeScript |
| [yt-dlp/yt-dlp](https://github.com/yt-dlp/yt-dlp) | 217,468 | Python |
| [n8n-io/n8n](https://github.com/n8n-io/n8n) | 214,961 | TypeScript |
| [ossu/computer-science](https://github.com/ossu/computer-science) | 213,897 | HTML |
| [anthropics/skills](https://github.com/anthropics/skills) | 210,748 | Python |
| [vuejs/vue](https://github.com/vuejs/vue) | 210,590 | TypeScript |
| [microsoft/markitdown](https://github.com/microsoft/markitdown) | 203,571 | Python |
| [tensorflow/tensorflow](https://github.com/tensorflow/tensorflow) | 200,305 | C++ |
| [521xueweihan/HelloGitHub](https://github.com/521xueweihan/HelloGitHub) | 197,099 | Python |
| [trekhleb/javascript-algorithms](https://github.com/trekhleb/javascript-algorithms) | 196,786 | JavaScript |
| [microsoft/vscode](https://github.com/microsoft/vscode) | 194,645 | TypeScript |
| [ohmyzsh/ohmyzsh](https://github.com/ohmyzsh/ohmyzsh) | 191,491 | Shell |
| [ollama/ollama](https://github.com/ollama/ollama) | 191,039 | Go |
| [jackfrued/Python-100-Days](https://github.com/jackfrued/Python-100-Days) | 188,219 | Jupyter Notebook |
| [flutter/flutter](https://github.com/flutter/flutter) | 181,768 | Dart |
| [twbs/bootstrap](https://github.com/twbs/bootstrap) | 175,253 | JavaScript |
| [huggingface/transformers](https://github.com/huggingface/transformers) | 170,143 | Python |
| [langgenius/dify](https://github.com/langgenius/dify) | 163,532 | Python |
| [open-webui/open-webui](https://github.com/open-webui/open-webui) | 161,723 | Svelte |
| [anthropics/claude-code](https://github.com/anthropics/claude-code) | 160,095 | TypeScript |
| [Genymobile/scrcpy](https://github.com/Genymobile/scrcpy) | 158,840 | C |
| [Comfy-Org/ComfyUI](https://github.com/Comfy-Org/ComfyUI) | 152,471 | Python |
| [langchain-ai/langchain](https://github.com/langchain-ai/langchain) | 151,085 | Python |
| [vercel/next.js](https://github.com/vercel/next.js) | 144,128 | JavaScript |
| [ggml-org/llama.cpp](https://github.com/ggml-org/llama.cpp) | 140,209 | C++ |
| [golang/go](https://github.com/golang/go) | 138,428 | Go |
| [excalidraw/excalidraw](https://github.com/excalidraw/excalidraw) | 137,864 | TypeScript |
| [krahets/hello-algo](https://github.com/krahets/hello-algo) | 133,492 | Python |
| [shadcn-ui/ui](https://github.com/shadcn-ui/ui) | 131,296 | TypeScript |
| [kubernetes/kubernetes](https://github.com/kubernetes/kubernetes) | 127,871 | Go |

## 复现要点

```bash
# 1) 取高星仓库列表（需已登录的 gh CLI）
gh search repos --stars='>30000' --sort=stars --order=desc --limit 100 \
  --json fullName,stargazersCount,description,language,forksCount,homepage

# 2) 取单个仓库默认分支 README 原文
gh api -H "Accept: application/vnd.github.raw" repos/{owner}/{repo}/readme
```

## 局限

- star 数与仓库归属会随时间变化；部分仓库在研究期间发生改名或迁移，链接以抓取日为准。
- 样本偏向头部超级项目（最低 12.7 万 star），不代表中小型热门项目；它们往往更缺设计资源，README 可以更短更朴素，但第一屏原则相同。
- 自动统计对 HTML 写法、CJK 词数、徽章图片识别有误差；本 skill 只采用经人工复核的粗粒度数字。
- 写法是从样本归纳的常见做法，不是 GitHub 官方规范，也不是成功的充分条件。产品本身、文档质量与社区运营同样决定一个仓库是否受欢迎。
