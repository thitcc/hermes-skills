# Hermes skills

Reviewed agent skills for Hermes. Each package has a specific job, offline checks, and a versioned evaluation.

| Skill | Version | Use it to | Review |
| --- | --- | --- | --- |
| [agent-skill-creation](skills/agent-skill-creation/SKILL.md) | 1.0.0 | Create or refactor a reusable skill, starting with a failing example and the smallest useful structure. | [Authoring](evaluations/agent-skill-creation/1.0.0.md) |
| [agent-skill-evaluation](skills/agent-skill-evaluation/SKILL.md) | 2.0.2 | Discover, inspect and compare skills before adoption. Check local capabilities first. | [Evaluation](evaluations/agent-skill-evaluation/2.0.2.md) |

## Verify locally

Use Python 3.11 or newer with PyYAML installed. Run from the repository root:

```sh
python -B tests/run.py
```

The suite runs offline. It does not install skills, contact registries or rerun model experiments. Live discovery requires Hermes and authorization to share public search terms with external catalogs. Use the authoring helpers only with trusted drafts in a private workspace.

## Review policy

Only the directories in `skills/` are runtime packages. Keep development tests and redacted [evaluation evidence](evaluations/README.md) outside the packages, except for diagnostics needed by installed skills. Never replace an entire Hermes profile with this repository.

Require an independent evaluation and owner approval for each version before admission. Both versions listed above received owner approval for this submission. The original reviewer verdict in `evaluations/final-review.json` predates that approval and preserves the SHA-256 digests of the reviewed files. Changes to a package require fresh review.
