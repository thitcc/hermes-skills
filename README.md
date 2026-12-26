# Hermes skills

Reviewed agent skills for Hermes. Each package has a specific job, offline checks, and a versioned evaluation.

| Skill | Version | Use it to | Review |
| --- | --- | --- | --- |
| [agent-skill-creation](skills/agent-skill-creation/SKILL.md) | 1.0.0 | Create or refactor a reusable skill, starting with a failing example and the smallest useful structure. | [Authoring](evaluations/agent-skill-creation/1.0.0.md) |
| [agent-skill-evaluation](skills/agent-skill-evaluation/SKILL.md) | 2.0.2 | Discover, inspect and compare skills before adoption. Check local capabilities first. | [Evaluation](evaluations/agent-skill-evaluation/2.0.2.md) |
| [code-documentation](skills/code-documentation/SKILL.md) | 0.3.1 | Document a source contract on request or by project policy. Manual pilot only. | [Scope and limitations](evaluations/code-documentation/0.3.1.md) |

## Try the documentation pilot

Start with a review, not an automatic edit. Supply the entry and just the relevant language guide alongside a trusted snippet. Ask for a documented claim that contradicts the code, its location and the smallest correction. Review the diff before accepting changes, including behavior outside the requested boundary.

For a policy shared across modules, keep the decision in the project rather than in the skill. The [project knowledge example](examples/project-knowledge/README.md) includes a short index, a decision template and an offline Go example. It works without installing a skill.

## Verify locally

Use Python 3.11 or newer with PyYAML installed. Run from the repository root:

```sh
python -B tests/run.py
```

The suite runs offline. It does not install skills, contact registries or rerun model experiments. Live discovery requires Hermes and authorization to share public search terms with external catalogs. Use the authoring helpers only with trusted drafts in a private workspace.

## Review policy

Only the directories in `skills/` are runtime packages. Keep development tests and redacted [evaluation evidence](evaluations/README.md) outside the packages, except for diagnostics needed by installed skills. Never replace an entire Hermes profile with this repository.

Require an independent evaluation and owner approval for each version before admission. The original `evaluations/final-review.json` covers only the authoring and evaluation packages and predates their approval. The documentation pilot has a separate review and file manifest. Repository inclusion does not authorize automatic installation. Changes to a package require fresh review.

## License

These skills are free to use under the [MIT License](LICENSE). If you redistribute a skill on its own, include a copy of `LICENSE` with it.
