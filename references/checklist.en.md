# README pre-delivery checklist

[中文](checklist.md) | [English](checklist.en.md)

Tick every item. For any "no", either fix the draft or explain why in the delivery note.

## Facts and honesty

- [ ] Install, run, and build commands come from repository configuration or actual execution, not memory.
- [ ] Runtime versions, system requirements, and prerequisites match the repository configuration.
- [ ] Features, supported formats, platforms, integration counts, and benchmarks have sources; numbers carry a source and date or can be reproduced from the repository.
- [ ] No invented users, download counts, stars, "used by X", awards, or media mentions.
- [ ] Preview/experimental/EOL/deprecation/breaking-change/security notes/telemetry disclosures (when applicable) sit near the first screen and say exactly what they mean.
- [ ] The license name matches the LICENSE file and is linked.
- [ ] Stale content is removed; when rewriting, still-valid links, acknowledgements, and license information from the original are kept.

## First screen (first 25–40 lines)

- [ ] There is a clear project name (H1 or logo/banner); a page without H1 still has an unmistakable visual title.
- [ ] One sentence answers: what is it, who is it for, what problem does it solve. No empty adjectives.
- [ ] App/UI/CLI projects show a real screenshot, GIF, or terminal output; libraries show a minimal example or logo.
- [ ] 0–4 badges, informative and clickable; no decorative badge wall.
- [ ] One clear row of main links (Docs / Quick start / Website / Community as appropriate).
- [ ] The fastest working path is visible near the top: prerequisites + command + expected result.
- [ ] Multilingual projects show a language switch at the top and every language file links to the others.

## Value and body

- [ ] The right archetype was chosen (library / app / list / opinionated / navigation page) instead of forcing a template.
- [ ] "Features/capabilities" has 3–6 bullets, each with a concrete mechanism, object, number, or outcome — not restatements.
- [ ] Features describe user benefit and usability, not bragging about internals.
- [ ] Reference material was not copied wholesale: the README gives entry points, details link to docs.
- [ ] Installation puts the most common path first; platforms/shells are separate; other methods are linked.
- [ ] Quick start tells readers what they will see (URL, file, output) and links to the next step.
- [ ] Examples are the smallest runnable code/command with real output; values the user must replace are clearly marked.
- [ ] Configuration lists only the necessary minimum; complex configuration links to the reference docs.
- [ ] Community, contribution, and security-disclosure channels are real and reachable; contributing is short and links CONTRIBUTING / good first issues.
- [ ] License is at the end; sponsors/commercial content is its own section and does not block the main path.

## Boundaries and trade-offs (what it cannot do, what to leave out)

- [ ] Besides what it can do, the README says near the top what it cannot do, what it is not, who it is not for (`Not for you if…`), and its known limits and trade-offs.
- [ ] Necessary prerequisites are clear: OS/runtime versions, hardware (GPU/VRAM), accounts, network access, Docker, etc. Be concrete where possible.
- [ ] Planned/experimental/not-yet-supported capabilities are labelled honestly; the roadmap is not presented as available today.
- [ ] Limits are real statements that affect a reader's decision — no legal disclaimer essay, no fake humility.
- [ ] No detailed technical principles, long architecture essays, algorithm derivations, or source walkthroughs in the README; at most one "why it is designed this way" sentence plus a link.
- [ ] No pile of complex jargon, acronyms, internal codenames, or academic terms; unavoidable terms get one plain sentence at first mention; concepts that cannot be explained in one plain sentence are moved out of the README.
- [ ] The full API/config/CLI reference, changelog, team lists, hiring, long sponsor ads, full license text, and detailed contribution rules are not expanded in the README — one line plus a link instead.
- [ ] "Does the reader need this to decide whether to use it and how to start?" was the filter; details that fail it are linked out.

## Format and readability

- [ ] Length matches the content: ordinary tools should aim for 100–200 lines; add a TOC only beyond 300 lines or many sections.
- [ ] Heading hierarchy is correct: one H1, body starts at H2, no skipped levels; headings make sense on their own.
- [ ] Paragraphs are short (1–3 sentences); lists and tables are used well, not as default layout.
- [ ] Every code block has a language; fences are closed; commands work after copy-paste.
- [ ] Links work: in-repo relative paths (including anchors) exist; external links go to final destinations, not search pages.
- [ ] Images have alt text, use relative paths or stable hosting, and stay readable in light/dark themes.
- [ ] Emoji, bold, and alerts are restrained and consistent throughout.
- [ ] Spacing, punctuation, project-name casing, and terminology are consistent.
- [ ] No leftover `TODO`, `TBD`, `Lorem ipsum`, `{placeholder}`, `example.com`, etc. (unless explicitly marked for the user to fill in and already disclosed).

## Links and navigation (help readers jump straight to what they want)

- [ ] Every "want to know more" hook in the prose has a contextual link: after the positioning sentence, capability bullets, and usage notes, readers can jump directly to the matching about, vision, usage, layout, or FAQ page.
- [ ] Link text itself says where it goes ("Current collection and repo layout", "FAQ", "Contributing"), not "click here", "details", or "more" (short labels in the top nav are fine).
- [ ] Almost every badge links to a useful page (live demo, contributing guide, wishlist, contribution checklist, license, etc.); badges are not pure decoration.
- [ ] A quick nav row sits at the top (Live demo / Vision / How to use / More, or TOC anchors) so readers can pick by goal.
- [ ] The README ends with a "Learn more / More" index: icon + bold linked title + one-sentence summary, covering the independent docs such as about, vision, layout, contributing, FAQ, license, and credits.
- [ ] Links point to the most precise location (subpage or `#anchor`, e.g. `CONTRIBUTING.md#checklist`), not just the repo homepage.
- [ ] In-repo links use relative paths and actually exist; external links go to final destinations rather than search pages; no empty links, placeholder URLs, or repeated copies of the same link.
- [ ] Link-rich without hurting readability: the prose is not turned into a link dump for density; see the HTML Concept Labs README for a reference density (about 67 lines, 24 non-badge links, 18 targets) — every link there is worth clicking.
- [ ] Tool hint: run `scripts/readme_audit.py` to see the link-count hint; it only counts links, so whether they lead where readers actually want to go still needs human judgment.

## Voice and wording (don't scare readers away)

- [ ] Plain language: a smart developer hearing about the project for the first time understands the first screen, installation, and limitations; no jargon wall or condescending lecture.
- [ ] No words that imply "this is easy" (`simply` / `just` / `obviously` / `of course`, "even a beginner can", etc.); steps are written out directly.
- [ ] No marketing and no putting competitors down: no "revolutionary, ultimate, world-leading, game-changing, best X ever"; facts, numbers, and concrete scenarios do the persuading.
- [ ] Confident but not exaggerated: no promises the project cannot keep, no empty vision; opinionated projects can take a stance while keeping facts objective.
- [ ] Active, short, equal: address the reader as "you"; English reads like natural English, Chinese like natural Chinese, with no translationese.
- [ ] One consistent personality throughout: not an ad at the top, a paper in the middle, and a disclaimer at the end.
- [ ] Read-aloud test: after hearing/reading the first screen, installation, and limitations, someone unfamiliar with the project can say "what it is, what it does, what it costs".
- [ ] If `humanizer-zh` / `humanizer` is installed, the draft went through it before delivery; facts, commands, numbers, limits, and links were left intact.

## Bilingual sync (when maintaining more than one language)

- [ ] When the repository already has an English version (`README.en.md`, etc.), it was updated in the same round rather than editing Chinese only.
- [ ] When creating, both Chinese and English were produced together; no placeholder English file was left behind.
- [ ] Both files carry a language switch near the top; filenames and casing match reality and point to the correct counterpart.
- [ ] Heading levels and section order match one-to-one; sections added, removed, or renamed were changed on both sides.
- [ ] Code block count and content match exactly; commands, package names, product names, code identifiers, and URLs were not altered by translation.
- [ ] Version numbers, runtime requirements, default addresses/ports, config defaults, platform lists, performance numbers, and dates match on both sides.
- [ ] Status warnings, security/telemetry notes, capability boundaries/known limitations/prerequisites, license, and third-party acknowledgements are kept on both sides — not deleted from one.
- [ ] Neither version has a jargon wall, marketing speak, or condescending tone that only exists in one language; both still sound human after translation.
- [ ] Both versions share the same "link map": links point to the matching language document, and positions, counts, and structure correspond — nothing was removed on one side while left behind on the other.
- [ ] Translations of removed sections or old numbers do not linger in the other language; English is not "new Chinese + stale English".
- [ ] English reads as a natural rewrite, not machine translation; terminology matches the project's existing English docs.
- [ ] `scripts/readme_audit.py` was run on both files, and the paired check (heading levels, code blocks, language-switch links) passed.
- [ ] The delivery note lists the paths of every language version and what was synced.

## Tooling and final delivery

- [ ] `scripts/readme_audit.py` was run on **every language version**, with no unexplained errors or warnings.
- [ ] The full text was read through (at least mentally read the first 10 lines and each section's first sentence aloud), and repetition and filler were removed.
- [ ] The delivery note includes: README path(s), missing material (screenshots/real output/license, etc.), which commands were verified, and which were not.
- [ ] The user's only original was not overwritten without consent; the relationship between rewrite and original is explained.
