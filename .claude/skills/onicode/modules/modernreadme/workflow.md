---
name: modernreadme
description: Restyle the current project's README with the Field Manual theme and build a matching standalone HTML edition.
---
# Modern README

Run against the current project. One invocation delivers a GitHub README, its local artwork and a self-contained browser edition. Resolve icons/ and theme/ relative to this workflow file. Files in theme/ are templates: every `{{TOKEN}}` in them gets replaced, and none may reach an output.

## 1. Read the project

Identify GitHub's displayed README (check .github/, root, then docs/) and its source if generated. Prefer the existing README. For a project without one, create README.md at the root. For generated or non-Markdown READMEs retain the project's established source and format, and make sure the actual rendered entry gets the supported presentation.

Read the existing guide and manifests, identify the audience, and verify one useful quick start. Inventory license, attribution, badges, translations, screenshots, reference links, warnings and custom sections. Preserve project-specific meaning. Note every link that targets a README heading (its own contents list, other docs, manifests), because step 3 must keep those working.

On a repeat run, find the earlier output first (the picture block, heading icons, modernreadme-assets/, the HTML edition) and refine it in place. Never add a second poster, icon or section.

## 2. Customize the poster

Use the bundled **Field Manual** theme. Fill theme/wave-light.svg and theme/wave-dark.svg with identical wording, uppercase and XML-escaped:

| Token | Content | Limit |
|---|---|---|
| `{{PROJECT}}` | The project's actual name | 40 characters |
| `{{KIND}}` | What the project is, in two or three words (CLI TOOL, HTTP LIBRARY) | 40 characters |
| `{{PLATFORM}}` | The verified platform or runtime (NODE.JS 20+, CLAUDE CODE) | 60 characters |
| `{{LINE1}}` | First line of a short action headline (BUILD THE) | 6 to 12 characters |
| `{{LINE2}}` | Second line, ending the phrase (DOCS.) | 4 to 9 characters |

The headline is stretched to its textLength, so set each one to about 65 per character, spaces included: at most 600 for line one and 530 for line two, which sits on the highlight bar. The stock 570 and 425 suit 9 and 5 characters. Change nothing else in the artwork: keep the warm-paper grid, high-contrast typography, axonometric paper stack and fluorescent yellow highlight.

If the README already has a branded header, favor the project's identity: keep that header and skip the poster.

## 3. Restyle the README

Set the real project title as selectable text, followed by a one-sentence purpose, then the poster in a picture element:

~~~html
<picture><source media="(prefers-color-scheme: dark)" srcset="modernreadme-assets/wave-dark.svg"><img src="modernreadme-assets/wave-light.svg" alt=""></picture>
~~~

Write the filled posters and the icons you use into a dedicated modernreadme-assets/ directory beside the README. Use relative paths, skip identical files, and preserve unrelated or customized files there.

Lead from purpose to first successful usage, then to deeper documentation. Keep commands selectable in fenced blocks. Keep images responsive with intrinsic sizing, and give informative images meaningful alt text. Build the GitHub edition from Markdown plus supported HTML (picture, img, details where useful). Keep CSS out of it. Avoid repeated cards, decorative labels, fake badges and wide tables.

Put an icon beside selected headings, leaving the heading text intact:

~~~markdown
## <img src="modernreadme-assets/install.svg" width="24" height="24" alt=""> Install
~~~

Use only icons that fit the section: install (setup), terminal (commands and usage), code (API and examples), guide (documentation), modules (architecture, plugins), workflow (process, contributing), test (testing), license. A section with no fitting icon gets none.

An icon in front of the heading text changes GitHub's anchor: the heading above gets `#-install`, not `#install`. Keep every link noted in step 1 working. Point links you control (the README's own contents list, docs in the repository) at the new anchor, and leave the icon off any heading that outside links target. Preserve existing heading wording wherever possible for the same reason.

## 4. Build the HTML edition

Produce modernreadme.html next to the README, or a free descriptive filename if that path belongs to unrelated work. Fill theme/page.html:

| Token | Content |
|---|---|
| `{{TITLE}}` | The project title as plain text |
| `{{SUMMARY}}` | The one-sentence purpose |
| `{{ART}}` | `<picture><source media="(prefers-color-scheme: dark)" srcset="DARK"><img class="wave" src="LIGHT" width="1200" height="310" alt=""></picture>`, or the project's own header image with class wave and meaningful alt |
| `{{NAV}}` | One `<a href="#id">Heading</a>` per section, in order |
| `{{SECTIONS}}` | One `<section id="id"><h2><img src="ICON" width="24" height="24" alt="">Heading</h2>…</section>` per second-level heading, the img only where the README has an icon |

Mirror the verified README content, including deeper sections, links and code examples. Deeper headings become h3. The template styles p, ul, ol, pre with code, inline code, blockquote, table, details, hr and img, so use those elements and add no style attributes. Content between the summary and the first heading goes in an opening section. Use each heading's plain slug as its section ID (install, build-the-docs), without the leading hyphen an icon adds on GitHub, and rewrite in-page links to match. Add class="wide" to a section that holds a table, wide code, or far more content than its neighbors.

HTML-escape text, attributes and code. Embed the filled posters and selected icons as `data:image/svg+xml;base64,` URIs, and repo-local content images where practical. Resolve other links to the same destinations as in the GitHub edition. Set the html lang attribute when the README is not in English. Keep the HTML portable: no scripts, no remote fonts.

## 5. Check and report

Search every output for `{{` and for wording that belongs to another project. Both must come back empty. Verify heading links, image paths, code examples and retained content against the inventory from step 1.

Open both outputs or preview locally when possible. Inspect the HTML at a phone width and a desktop width in light and dark modes. The narrow layout must not scroll sideways as a page. Compare the result with the previous version on a repeat run and confirm nothing is duplicated.

Report output paths, what was checked and how, and any rendering limits. Leave committing, publishing and deployment to the user.
