---
name: agent-skill-creation
description: "Use when authoring or refactoring reusable agent skills."
version: 1.0.0
author: Hermes Agent
license: MIT
metadata:
  hermes:
    category: software-development
    tags: [authoring, skills, testing, progressive-disclosure]
    related_skills: [agent-skill-evaluation, test-driven-development]
---

# Build a skill from an observed gap

## When to Use

Create, revise or refactor an agent skill, including its triggers, instructions, fixtures and helpers. Keep all skill files in English. Reply in the user's language.

## When Not to Use

Do not activate for a normal task that merely uses a skill, a one-off transformation, or an inquiry about finding, comparing or installing an existing package. Route selection and independent adoption decisions to `agent-skill-evaluation`. Never recurse between authoring and evaluation. A recommendation is not permission to install or publish.

## Workflow

Before handling external input or introducing any side effect, read `references/security.md` and verify scope. No secrets, unapproved third-party execution, destructive changes or external writes. Implementation regression tests belong here; independent adoption reviews belong to the evaluator.

Follow the smallest applicable route below. Read a supporting file only when its condition holds. In Hermes use `skill_view` with this skill's name and a relative file path. Keep test artifacts outside the installable folder. With text-only constraints describe the plan, never claim execution.

1. **Need.** What recurring problem is missing from local tools or skills? Would a script alone suffice? **Can one SKILL.md do the job?** Default to one file for a single short workflow. State why and what would justify splitting or merging later. Revisit during implementation. No directory without a concrete use. For unclear scope see `references/requirements.md`.
2. **Contract.** Define a real trigger, a similar request that must not trigger (give a concrete counterexample), inputs, outputs, failure behavior, allowed effects and observable acceptance criteria. For complex contracts use `templates/specification.md`. Before writing instructions, run an unaided case or the current version against the same criteria. Record an actual miss. If already sufficient, stop or narrow the gap.
3. **Architecture.** Keep critical safety rules and routing here. For multiple workflows see `references/architecture.md`; for expensive or conditional context use `references/progressive-disclosure.md`. Map every optional resource directly to a reason to read or run it. Reuse existing capabilities first.
4. **Build.** Use RED → GREEN → REFACTOR for both instructions and code. Implement only what resolves the failure, then rerun the same case. The model interprets intent and makes decisions; code performs deterministic work. See `references/instruction-writing.md` for wording, `references/scripting.md` for helpers and `references/refactoring.md` for existing packages. For new drafts use `templates/skill.md` or `scripts/scaffold.py` in a staging workspace; for new optional guidance use `templates/reference.md`. Never overwrite existing user work.
5. **Verify.** Use `references/testing.md` for execution and `templates/test-case.yaml` for reusable cases. Test a match, a near miss, failure, correct routing and regression after cleanup. Run `scripts/validate.py` for local structure. For split decisions compare routes with `scripts/analyze-context.py`.
6. **Independent evaluation.** Provide a clean reviewer with the exact candidate, preset rubric, constraints and redacted evidence, not your preferred conclusion. Request `agent-skill-evaluation` without triggering another build. Fix blockers test-first. If unavailable, label self-review and keep approval pending.
7. **Release.** See `references/versioning.md` and `templates/release-checklist.md` for handoff. Report version, observed results, gaps and rollback. Require explicit user approval for repository admission. A passed test is not release approval.
