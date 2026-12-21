---
name: code-documentation
description: "Use for source docs by request or project rule, not READMEs."
version: 0.3.1
author: Hermes Agent
license: MIT
metadata:
  hermes:
    category: software-development
    tags: [comments, contracts, documentation]
    related_skills: [requesting-code-review]
---

# Source documentation

## When to Use

Document source only on request or under an applicable project rule. Follow intent and local style. Respect explicit timing unless mandatory instructions conflict; clarify first.

- **Integrated:** while implementing, document only the affected contract. Do not choose an algorithm for easier prose. Verify behavior independently of comments.
- **Post-implementation (existing code or deferred pass):** start from the completed snapshot. Change documentation only. Check the diff and relevant authorized tests; report limits. Keep executable tokens, signatures, formatting, notices, directives and their positions, tool metadata and runtime behavior (including Python `__doc__`) unless explicitly authorized.
- **Review:** no edits. Give location, evidence and smallest correction. For independent review use a fresh context with the artifact and contracts.

## When Not to Use

Ordinary implementation without a documentation rule needs no extra pass. Exclude explanations, README files, external manuals, architecture and skill authoring.

## Preserve decisions

Change the smallest useful span. What would a caller misunderstand or a maintainer break? State that constraint once. Keep still-valid decisions and known reasons even when unrelated to this edit; do not implement unrelated behavior. Link shared policy to its approved source rather than copying a changing table into code. No new registry required.

Check claims against code, tests and applicable decisions. Preserve history outside a successor's scope and dates. Proposals are not approvals. Correct clear prose errors in scope. Report conflicts separately; ask if missing evidence blocks correctness. Never invent intent, silently fix code or add tests in a docs-only pass.

For an example alone, return the complete snippet in chat. No file writes, installs or server starts. For requested execution use existing tools; ask before installing or making persistent changes. Separate observed from illustrative results.

Read only the affected guide: `references/python.md`, `references/go.md`, `references/php.md`, `references/typescript.md` or `references/rust.md`. Explain unfamiliar Rust briefly in the reply, not in source or code-only outputs.
