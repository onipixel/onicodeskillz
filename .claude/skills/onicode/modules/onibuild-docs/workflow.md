---
name: onibuild-docs
description: Build and maintain the source-backed README and seven-page handbook for the current working tree.
---
# OniBuild Docs

Complete all phases for the repository containing the working directory. Find its root with git rev-parse --show-toplevel. If working in an unpacked source tree, use its top-level manifest and README to identify the root. Use the directory containing this file as the module directory.

## 1. Gather evidence

Run the bundled inventory with Python 3 from the project root. Invoke scripts/inventory.py from the OniCode installation directory with the project root as its argument. On Windows try py -3 when python3 is unavailable. If Python or Git is unavailable, use file search, inspecting first-party manifests, entry points, CI, tests, and public examples directly. Inventory output contains candidate paths only. Open the source before making a claim.

Read the existing README, specs, design notes, and roadmap for stated intent. Compare those promises with reachable code and supported configuration. Inspect workspace manifests to distinguish shipped applications, libraries, examples, and tooling. Include relevant working-tree changes. Skip build outputs and vendored dependencies. Keep credential values and private local configuration out of documents.

## 2. Follow behavior

Trace at least one representative operation from a public entry point through actual calls to an observable result. Link to stable relative paths and name important symbols. For a framework, show where application code hands off to framework code. For a queue, distinguish submission from completion and check the consumer binding. Identify an implemented error branch and its test, when available. For a static or declarative project trace its build or content lifecycle instead.

## 3. Write the deliverables

Update the root README in its existing capitalization and format, creating README.md when absent. Lead with what the project does and who uses it. Give a quick start with supported prerequisites, working directory, commands, and observable result where source permits. Include one real usage example, a test command when available, and a short linked guide to the handbook. Retain project-specific installation variants, license, attribution, badges, and contributor information. Preserve unrelated author edits. If the README is generated, edit its authoritative source and use the established local generator when available.

Write seven pages under docs/codebase/ using the seven matching Markdown templates beside this module in templates/. Read their prompts, then replace them with concise, repository-specific prose. Use relative links from each final page. Integrate existing pages in place. Where an authoritative guide already exists elsewhere, summarize and link to it. Avoid duplicate walkthroughs. State the scope of incomplete coverage in large repositories. For an absent capability, describe the evidence inspected. Mark an unresolved fact explicitly and continue without interrupting for routine choices.

## 4. Check and repair

For each page, verify the template's questions are answered or have a specific evidence gap. Open linked source files, confirm symbols, registration, defaults, execution order, and dependencies. Resolve every added local link from its containing file. Check that the root README reaches all seven pages directly or via linked navigation. Remove placeholders, empty headings and claims supported only by file names. Compare the diff against existing docs and preserve hand edits on repeat runs. Avoid date stamps and other edits that introduce churn on an unchanged tree.

Run relevant existing local docs checks and a safe quick-start smoke test when prerequisites permit. Distinguish commands actually executed from commands checked against manifests or CI. Do not deploy, publish, commit, or alter application code as part of createdocs. Report written paths, verification performed, and any specific limits or differences between the spec and implementation.
