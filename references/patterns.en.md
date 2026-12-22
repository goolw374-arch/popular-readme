# 16 README techniques (15 highly starred samples + your HTML Concept Labs README)

[中文](patterns.md) | [English](patterns.en.md)

> Excerpts come from default-branch READMEs on GitHub (captured 2026-12-22) and are trimmed to the key lines. Links point to the repositories; quotes are here to study structure only — use your own facts and wording when writing your README.

## 1. React: one-sentence definition + three "label: explanation" bullets

**Excerpt** ([react/react](https://github.com/react/react))

> React is a JavaScript library for building user interfaces.
>
> * **Declarative:** React makes it painless to create interactive UIs…
> * **Component-Based:** Build encapsulated components that manage their own state…
> * **Learn Once, Write Anywhere:** We don't make assumptions about the rest of your technology stack…

**Why it works**: the first sentence is "noun + category + purpose" with no adjectives. Each of the three traits opens with a bold label and covers one design trade-off. The README is short because installation, docs, and examples are all routed to the official website.

**How to imitate**
- First sentence: `{Project} is a {category} for {audience} that {core job}.`
- Pick 2–4 genuinely different traits and write `**Label:** concrete explanation`; no "high-performance, easy-to-use, extensible".
- Give a next step on the first screen: `Learn how to use {Project} in your project → {docs URL}`.

## 2. MarkItDown: concrete positioning + support scope + a prominent safety note

**Excerpt** ([microsoft/markitdown](https://github.com/microsoft/markitdown))

> MarkItDown is a lightweight Python utility for converting various files to Markdown for use with LLMs and related text analysis pipelines.
>
> > [!IMPORTANT]
> > MarkItDown performs I/O with the privileges of the current process… Sanitize your inputs in untrusted environments…

It is followed by a "MarkItDown currently supports the conversion from:" list — PDF, PowerPoint, Word, Excel, audio, and more — ending with "… and more!".

**Why it works**: one sentence gives language, form (utility), and input/output; then comes a comparison with similar tools (textract) and a checkable support scope. The safety note uses GitHub alert syntax near the top instead of hiding deep in the docs.

**How to imitate**
- Put concrete nouns in the positioning sentence: `a {language} {type} that turns {input} into {output}`.
- List the support scope without turning the feature list into an unfocused dictionary.
- When there is a security boundary, privacy impact, or destructive default, say it on the first screen with `> [!IMPORTANT]` or `> [!WARNING]`.

## 3. OpenClaw: the first screen covers what, why, and how to install at once

**Excerpt** ([openclaw/openclaw](https://github.com/openclaw/openclaw))

> # OpenClaw 🦞 — Your assistant, on your devices, in your chats
>
> OpenClaw is an open-source AI assistant that runs on your own computer and meets you in the channels you already use: Discord, iMessage, Slack, Teams, Telegram, WhatsApp, and 20+ more, plus native apps for macOS, iOS, Android, Windows, and Linux. …
>
> **Yours, with no catch.** State, memory, and credentials live on your hardware…

First-screen order: tagline-style H1 → light/dark banner (`<picture>`) → badge row (CI, npm, Node, License, Discord) → positioning paragraph → trust points → link row (Website · Docs · Getting started · FAQ) → `## Install` (bash and PowerShell separately) → `## Quick start`.

**Why it works**: the positioning paragraph is full of verifiable specifics (channel names, platform names, "20+ more"), not "all-powerful". Trust and telemetry get their own paragraph with a bold lead, so readers do not have to guess. Installation is one command per OS, and other deployment paths are only links.

**How to imitate**
- Define the product through the channels/platforms/formats the reader knows, not piles of abstract adjectives.
- End the first screen with one row of main entry points; split install blocks by platform.
- Follow installation with a 1–2 step quick start and tell readers what success looks like.

## 4. Dify: a benefit as the title, and one sentence that explains the product

**Excerpt** ([langgenius/dify](https://github.com/langgenius/dify))

> # Build AI agents and workflows with Dify
>
> Use Dify's open-source visual editor to connect models, tools, and data. Publish a web app or API.

A CTA row follows: `Try Dify Cloud · Self-host with Docker · Documentation`, then a product screenshot and the language list.

**Why it works**: the H1 is not "Dify" but the thing the user wants to accomplish, with the product name at the end. The subhead covers form and action; the CTAs serve both "try it now" and "self-host" readers.

**How to imitate**
- An H1 may be `{verb phrase}, with {Project}`; if the project name is already well known, use the name plus a positioning sentence.
- Follow the title with 1–2 lines of explanation and 2–4 entry links, at least one pointing to the fastest working path.
- Every item in the entry row is a clickable action; no "learn more".

## 5. Excalidraw: badges do not steal the show; every feature has detail

**Excerpt** ([excalidraw/excalidraw](https://github.com/excalidraw/excalidraw))

> An open source virtual whiteboard with a hand-drawn style, collaborative and end-to-end encrypted.
>
> ## Features
> - 💯 **Free and open source**: MIT licensed.
> - 🎨 **Infinite canvas**: zoom and pan without running out of room, with a minimap to find your way around.
> - ⚒️ **Wide range of tools**: rectangle, diamond, ellipse, arrow, line, free-draw, text, sticky notes, frames, web embeds, laser pointer, eraser and more.
> - ➡️ **Arrows that follow your shapes**: arrow binding, labeled arrows and elbow arrows.
> - 🔀 **Flowcharts from the keyboard**: Ctrl/Cmd+arrow keys add the next node, Alt+arrow keys move between nodes.

**Why it works**: the banner's alt text gives the full positioning first; the link row has only five items. Every feature is emoji + bold concept + **specific mechanism** after the colon (shortcuts, supported shapes, export formats). Readers can picture the use case.

**How to imitate**
- Write feature bullets as `**Concept**: what it actually does (objects, actions, limits, shortcuts, formats)`.
- One selling point per bullet; delete bullets you cannot make concrete.
- Keep badges such as license, downloads, CI; one row for links, not three rows of social buttons.

## 6. Ollama: a five-word benefit sentence + per-platform downloads

**Excerpt** ([ollama/ollama](https://github.com/ollama/ollama))

> Start building with open models. Access the latest releases locally or in the cloud with complete privacy.
>
> ## Download
> ### macOS
> ```shell
> curl -fsSL https://ollama.com/install.sh | sh
> ```
> or [download manually](https://ollama.com/download/Ollama.dmg)

Windows, Linux, and Docker each get their own block or note, followed by Libraries (Python/JS SDKs) and Community links.

**Why it works**: two sentences give the action, object, and benefit (local/cloud, privacy). Installation is not lumped into one paragraph; readers on each platform read only their block, copy a command directly, and get a manual-download link too.

**How to imitate**
- A positioning formula: `{Verb} {product value}. {Where it works}, {what benefit it gives}.`
- Split installation by OS/package manager/container; the heading is the reader's environment.
- Per platform, give the fastest command plus a manual download link; do not paste a script without saying what it does.

## 7. n8n: capabilities stated as outcomes; quick start reaches a working screen

**Excerpt** ([n8n-io/n8n](https://github.com/n8n-io/n8n))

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

**Why it works**: every capability has a checkable quantity or concrete action; the two install paths have a clear priority (script first, manual Docker as fallback); the last sentence shows what success looks like. Resources turns the five most-used entry points into a scannable list.

**How to imitate**
- "Key Capabilities / What you get": 4–6 bullets, each with at least one concrete noun or number.
- Quick start must state: prerequisites, which command to copy, and the address or result you should see.
- Group resources by purpose; no wall of 20 links.

## 8. Transformers: headings are tasks, not feature nouns

**Excerpt** ([huggingface/transformers](https://github.com/huggingface/transformers))

> ## Try a model
> ## Set up your coding agent
> ## Run inference
> ## Serve models
> ## Train models
> ## Use less memory and run faster
> ## Add or change a model

**Why it works**: every section title is something the reader wants to do (try a model, run inference, serve, train, save memory), so readers jump by task; a feature table made of nouns cannot do that. The top combines light/dark logos, CI/docs/version badges, and a long row of translation links.

**How to imitate**
- Rewrite "Features: Inference / Training / Serving" as verb phrases.
- Each task section gives only the smallest runnable snippet plus a link to deeper docs; do not move the whole API into the README.
- When there are many translations, use a compact language bar instead of a dozen one-per-line entries.

## 9. DeepSeek Harness: status warning + command + default outcome

**Excerpt** ([deepseek-ai/deepseek-harness](https://github.com/deepseek-ai/deepseek-harness))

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

**Why it works**: the project is still in developer preview and says plainly that compatibility will break and readers should read the safety notice first — that respects the reader's time rather than subtracting points. The Run section gives exactly one path and explains the command's outcome, flags, and how SSH differs.

**How to imitate**
- For preview/experimental status, known risks, or deprecation plans, state them in a small heading or alert near the top.
- Follow each command with one sentence: what it does, the default address/file/output, and what differs in common environments.
- Put running from source and contributing later in their own sections, linked to docs.

## 10. mattpocock/skills: state the stance first, then give a 30-second install

**Excerpt** ([mattpocock/skills](https://github.com/mattpocock/skills))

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

**Why it works**: an opinionated personal project uses first person to explain why it exists and how it differs, building trust; then it admits a cost (installing both duplicates everything) and uses collapsed blocks so each agent's users see only their own command. "30-second setup" in the heading lowers the barrier to trying it.

**How to imitate**
- Opinionated READMEs may take a stance: `I built {X} because {problem with status quo}.` But verifiable facts and capabilities must follow.
- Collapse multi-platform installation with `<details>`, one command block per platform; mention conflicts and prerequisites.
- Adding "What's inside" and "The workflow" shows how you actually use it — more credible than an abstract architecture diagram.

## 11. build-your-own-x: a hook sentence + an explanation sentence + categorized contents

**Excerpt** ([codecrafters-io/build-your-own-x](https://github.com/codecrafters-io/build-your-own-x))

> ## Build your own &lt;insert-technology-here&gt;
>
> This repository is a compilation of well-written, step-by-step guides for re-creating our favorite technologies from scratch.
>
> > *What I cannot create, I do not understand — Richard Feynman.*
>
> * [3D Renderer](#build-your-own-3d-renderer)
> * [AI Model](#build-your-own-ai-model)
> * [BitTorrent Client](#build-your-own-bittorrent-client)
> …（thirty category anchors）

**Why it works**: the title itself is a reusable hook; the second sentence explains what the list is and who it is for; the quote gives it a philosophy. A complete category index follows so readers can jump straight to their technology instead of reading a vision statement.

**How to imitate**
- For a resource list, the first screen needs at most three things: a hook title, a one-sentence explanation (what it contains, who it is for, how to use it), and a contents or search entry.
- Category names should be words readers search for; each entry is "link + one sentence on what it is / why it is worth reading", not bare links.
- Contributing rules, translations, and license belong in separate sections at the end.

## 12. free-programming-books: a community list explains how to use and how to contribute

**Excerpt** ([EbookFoundation/free-programming-books](https://github.com/EbookFoundation/free-programming-books))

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

**Why it works**: a huge list puts a search entry and stats badges at the top; Intro explains its origin and maintainers, building credibility; contributing, sharing, and translations are separate sections, lowering the barrier to joining. The list itself is organized by language/topic in `books/` and other files, with the README acting as the storefront.

**How to imitate**
- When a list exceeds hundreds of entries, keep only search/entry points, usage instructions, contribution rules, and top-level contents in the README; split details into sub-files.
- State inclusion criteria (e.g. "free", "accessible", "no piracy") and update cadence (HelloGitHub states it is updated on the 28th of every month).
- Put the translation list at the top or in a dedicated Translations section, with links to each other.

## 13. Next.js / shadcn/ui: a mature project's README is a navigation page

**Excerpt** ([vercel/next.js](https://github.com/vercel/next.js), [shadcn-ui/ui](https://github.com/shadcn-ui/ui))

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

shadcn/ui is even shorter: one positioning sentence (A set of beautifully designed components that you can customize, extend, and build on…) + one hero image + three sections: Documentation / Contributing / License.

**Why it works**: when the website and docs site are mature, the README's job is to send you to the right entry, not repeat tutorials. Both keep only the most actionable links and one value proposition. A short body is not less information: the space is spent on the docs site.

**How to imitate**
- If a library/framework has its own docs site: one positioning sentence + install/minimal example (or a docs entry) + 3–5 links is enough.
- Do not copy API docs that will go stale; link the official docs, learning path, examples, and discussion forum.
- In Contributing, say to read the contributing guide first and where good first issues live; security vulnerabilities go through private disclosure.

## 14. Vue 2: put EOL at the very top

**Excerpt** ([vuejs/vue](https://github.com/vuejs/vue))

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

**Why it works**: the first thing readers should know is "this version has stopped", so the README says it in the first paragraph and notes it is still available and where to upgrade. It does not pretend the project is actively maintained. The remaining sections keep the project's stable structure.

**How to imitate**
- When a project is unmaintained, migrated to a new version, security-fix only, experimental, or limited to certain platforms, replace marketing copy on the first screen with a plain statement.
- Give the alternative/upgrade path and dates; do not bury the status in release notes only.
- Keep the usual license, contributing, and community endings.

## 15. MarkItDown / ComfyUI / mattpocock-skills: state the limits, dependencies, and costs plainly

**Excerpt** ([microsoft/markitdown](https://github.com/microsoft/markitdown), [Comfy-Org/ComfyUI](https://github.com/Comfy-Org/ComfyUI), [mattpocock/skills](https://github.com/mattpocock/skills))

> NOTE: Image captioning and speech transcription rely on web-hosted services.
>
> Runs fully offline: core does not download anything unless you request it.
>
> Pick one per agent, because installing both gives you every skill twice.

**Why it works**: all three sentences talk about limits, dependencies, or costs rather than selling points: which features need the network, whether the default is offline, what happens if you install both. The words are everyday English (web-hosted services, download, install), so readers immediately know what they will pay and whether they are wasting their time. Stating boundaries does not drive users away; it reduces misuse and disappointment — and these are all highly starred projects in their fields.

**How to imitate**
- After the capability list, write 2–4 bullets on "what it cannot do / who it is not for / what it requires / known limits". Include only real limits that affect a reader's decision, not a legal disclaimer essay.
- Use concrete nouns and numbers: `Requires Node.js ≥ 22`, `Linux only`, `runs locally, no network`, `image captions rely on an online service`.
- You can say directly who it is not for: "If you need {X}, this is not the right tool." Helping readers leave early is respect, not a lost sale.
- Mark planned features as "planned"; never mix them into the supported list. Do not claim "powerful enough for anything".
- Write the whole section in everyday words. "Turn images into text" beats "multimodal visual representation"; if a term is unavoidable, explain it in one human sentence at first mention.

## 16. HTML Concept Labs (goolw374-arch/html-concept-labs): turn links into reading navigation

**Excerpt** ([goolw374-arch/html-concept-labs](https://github.com/goolw374-arch/html-concept-labs), README.md)

> [在线体验](https://goolw374-arch.github.io/html-concept-labs/) · [愿景](#愿景知识共享推动知识共产) · [使用方式](#使用方式) · [更多](#more)
>
> [→ 为什么做这个项目：四个「没画面」的困惑与三点信念](https://github.com/goolw374-arch/html-concept-labs/blob/main/docs/zh/about.md)
>
> ## 更多内容
> - 📖 **[这是什么](https://github.com/goolw374-arch/html-concept-labs/blob/main/docs/zh/about.md)** — 为什么做这个项目：四个「没画面」的困惑与三点信念
> - 💡 **[概念愿望单](https://github.com/goolw374-arch/html-concept-labs/blob/main/docs/zh/wishlist.md)** — 任何领域的概念都可以认领或补充
> - ❓ **[常见问题](https://github.com/goolw374-arch/html-concept-labs/blob/main/docs/zh/faq.md)** — 不会前端能做吗、必须用 three.js 吗、能放进课堂吗……

(The badges at the top also link "在线体验", "PRs Welcome", "Any Field", "Single File", and "License" to the live demo, CONTRIBUTING.md, the wishlist, the contribution checklist, and LICENSE respectively.)

**Why it works**: this README is only about 67 lines yet carries 24 non-badge links and 18 distinct targets (counted from Markdown links, excluding image URLs). Readers do not have to read it top to bottom: want to try it → "在线体验" at the top; want to know why it exists → "→ 为什么做这个项目" right under the positioning sentence; want to contribute → a badge or "参与共建" at the end; want FAQ, layout, or license → the annotated "更多内容" index. The link text itself is the table of contents: "当前收录与仓库结构", "概念愿望单", "贡献者与致谢" — not "click here". Badges are not decoration but buttons to the live demo, contributing guide, wishlist, and checklist; each item in the closing index is "icon + bold linked title + one sentence about what is inside", so readers know at a glance whether to click. Meanwhile "使用方式" explains in plain words how to run online or locally, which labs work offline and which need network access to load three.js — giving both entry points and boundaries.

**How to imitate**
- Make a list of "where the reader wants to go": live demo, why it exists, how to use it, layout/contents, contributing, wishlist/roadmap, FAQ, license, credits. Every destination gets at least one entry in the prose or the closing index.
- Put a contextual link wherever a paragraph makes readers want more (`[→ descriptive text](doc.md)`); finish with a "Learn more / 更多内容" index of "icon + **linked title** + one-sentence summary".
- Point badges at genuinely useful pages (demo, CONTRIBUTING, wishlist, license); do not just line up shields for decoration.
- Link to the most precise file or anchor (`CONTRIBUTING.md#checklist`, `CONTRIBUTING.md#credits`, `docs/zh/faq.md`); use relative paths inside the repo.
- Many links is not the same as a link dump: every link has a real destination and a sentence of context, no repeated copies of one link, no empty "click here" or "details".
- Keep the same link map across languages: Chinese links to Chinese docs, English to English docs; counts, positions, and structure align.
