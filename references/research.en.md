# Research notes: how highly starred GitHub repositories write their READMEs

[中文](research.md) | [English](research.en.md)

- **Captured**: 2026-12-22 (Asia/Shanghai)
- **Sample**: default-branch READMEs of 49 highly starred public repositories, about 1.7 MB in total
- **Purpose**: evidence for the rules in the `popular-readme` skill. Star counts and README contents change; this is a snapshot from that day.

## How the sample was drawn

1. GitHub search sorted by stars descending, taking the top 100 repositories with `stars:>30000` (`gh search repos --stars='>30000' --sort=stars --order=desc --limit 100`).
2. From those 100, a **purposive sample** of 49 across categories: learning/lists, AI/agents, frameworks/libraries, apps/CLIs, and mature infrastructure. Star range: 127,871–570,491.
3. Fetched each repository's default-branch README via the GitHub API (`gh api -H "Accept: application/vnd.github.raw" repos/{owner}/{repo}/readme`).
4. Scripts counted lines, headings, badges, code blocks, tables of contents, and other Markdown structure; representative READMEs from each category were then read manually, focusing on the first screen and section patterns.

**This is not a random sample**: the top 100 were drawn first, then 49 were picked by type. The head is dominated by learning/list repositories, so framework, app, and infrastructure projects were added deliberately. The numbers show direction, not laws that "every highly starred repository does this".

## Structural statistics (n=49)

| Metric | Result | What it means for writing a README |
| --- | --- | --- |
| Lines | Median 170; 27/49 (55%) < 200 lines; 13/49 (27%) < 100 lines; 11/49 (22%) > 500 lines | Short is fine. The 500+ line READMEs are mostly lists, tutorials, or READMEs that *are* the primary docs (public-apis, yt-dlp, system-design-primer, coding-interview-university) |
| Top badges | 18/49 (~37%) have ≥1 badge in the first 25 lines; 31/49 (~63%) have none | Badges are optional, not a star secret. If you add them, make them informative and clickable |
| Code blocks | 32/49 (65%) have ≥1 code block; 30/49 contain shell-like blocks; 19/49 have ≥3; among READMEs with code, the first block appears around the 45th non-empty line (median) | Install/usage examples usually appear early; libraries may show only a minimal example and link to docs |
| Table of contents | 10/49 (~20%) have an explicit TOC with anchors | Needed only for long documents or many sections |
| Emoji | 15/49 (~31%) use emoji | Optional. Leading feature bullets with emoji is common, but over 60% use none |
| Tables | 15/49 (~31%) contain tables | Mostly list entries, platform matrices, configuration options, or version comparisons; ordinary prose does not use tables |
| Screenshots/GIFs | Apps and consumer-facing projects almost always put a screenshot/hero image/GIF at the top (OpenClaw, Open WebUI, Excalidraw, ComfyUI, Ollama, Dify, n8n, HelloGitHub, hello-algo); 4 samples embed GIFs directly | For products with a UI, visual evidence almost always appears on the first screen |
| Language switch | Multilingual projects put a language bar or a single line at the top (Open WebUI, Dify, Transformers, DeepSeek Harness, HelloGitHub, etc.) | International projects should do the same; if you maintain only one language, do not show empty language links |

> Counting notes: line counts include blank lines; badges only count image links within the 25 lines around the top H1; code blocks are counted by ``` fences. HTML headings, Setext headings (`===`/`---`), and HTML `<img>` badges make heading/badge counts lower, so the body uses only coarse-grained, manually reviewed conclusions. Media image counts were not used for quantitative claims because avatars and badges contaminate them.

## Qualitative findings

1. **Type determines structure; one template does not fit all.** React/Next.js/shadcn READMEs are navigation pages; OpenClaw/n8n/Ollama first screens are product landing pages; build-your-own-x/free-programming-books first screens explain how to use the list; mattpocock/skills opens with the author's stance. See the five skeletons in `templates.en.md`.
2. **The first screen answers "what is it + who for + what will I see/run".** Highly starred projects almost always open with a checkable noun sentence or benefit sentence; "powerful, leading, next-generation" is rare. Apps usually follow the title with a screenshot or demo GIF and a single install command.
3. **Features sound like features, not adjectives.** Excalidraw writes "Ctrl/Cmd+arrow keys add the next node", n8n writes "1500+ integrations and 9,000+ workflow templates", ComfyUI writes "as low as 4GB vram + 8GB ram". Bullets without such detail can usually be deleted.
4. **Install commands come early, are copyable, and predict the result.** DeepSeek Harness immediately says `npx @deepseek-ai/dsh web` opens `http://127.0.0.1:3080` by default; n8n follows its Docker command with "Access the editor at http://localhost:5678"; OpenClaw separates bash and PowerShell blocks; Ollama splits macOS/Windows/Linux/Docker into subsections.
5. **Honesty is common.** DeepSeek Harness puts developer-preview and breaking-change warnings up front; Vue 2 opens with EOL; MarkItDown uses `[!IMPORTANT]` for the I/O privilege safety note; OpenClaw explicitly describes its daily update check and telemetry. None of this stopped them from being highly starred.
6. **Docs belong in docs; the README provides entry points.** React, Next.js, shadcn/ui, and Transformers do not turn the README into a full manual; they organize links by learning path or task. Among the long tail of very long READMEs, either the README is the content product (lists/tutorials) or it is the primary documentation (yt-dlp's options list).
7. **Opinionated projects can afford more personality.** mattpocock/skills uses first person — "not vibe coding" — to establish a stance before a 30-second install; the install commands, per-platform collapsing, and update method are still clear and concrete.
8. **Community and license endings are customary.** Most samples close with one to three of Contributing / Community / License; mature projects (Next.js) also give a separate security-disclosure route.
9. **Stating boundaries and talking like a human are common among highly starred projects too.** MarkItDown notes after its support list that image captioning and speech transcription rely on web-hosted services; ComfyUI says the core runs fully offline while optional paid API nodes must be enabled explicitly; mattpocock/skills warns that installing for two agents duplicates every skill; Vue 2 and DeepSeek Harness put EOL/preview warnings at the top. These sentences are short, concrete, and use everyday words — no pile of abstract jargon and no condescending "this is easy". These are hand-picked positive examples, not a claim that every sample is equally well written; the rules come from these practices plus user-experience reasoning, not from a statistical finding that "all highly starred repositories do this".
10. **Supplementary case (not counted in the 49-sample statistics): your HTML Concept Labs README is a model of "links as navigation".** In about 67 lines it has 24 non-badge links and 18 distinct targets: a top nav row (Live demo · Vision · How to use · More), contextual "→ …" links at the end of sections, badges turned into shortcuts to the live demo / CONTRIBUTING / wishlist / self-check checklist / LICENSE, and a closing "More" index of eight annotated entries with icons. The link text itself names the destination, so readers can jump straight to the document they want without reading the whole README. The case comes from the user-provided public [goolw374-arch/html-concept-labs](https://github.com/goolw374-arch/html-concept-labs) README (captured 2026-12-22).

## Sample list (star counts as captured on 2026-12-22)

| Repository | Stars | Primary language |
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

## Reproducing

```bash
# 1) 取高星仓库列表（需已登录的 gh CLI）
gh search repos --stars='>30000' --sort=stars --order=desc --limit 100 \
  --json fullName,stargazersCount,description,language,forksCount,homepage

# 2) 取单个仓库默认分支 README 原文
gh api -H "Accept: application/vnd.github.raw" repos/{owner}/{repo}/readme
```

## Limitations

- Star counts and repository ownership change over time; some repositories were renamed or transferred during the study, and links reflect the capture date.
- The sample skews toward top-tier "super projects" (minimum 127k stars) and does not represent smaller popular projects. Those often have fewer design resources; their READMEs can be shorter and plainer, but the first-screen principles are the same.
- Automated counts are imperfect for HTML markup, CJK word counts, and badge-image detection; this skill uses only coarse-grained figures that were manually reviewed.
- The techniques are common patterns induced from the sample, not official GitHub rules or a sufficient condition for success. The product itself, documentation quality, and community operations also determine whether a repository becomes popular.
