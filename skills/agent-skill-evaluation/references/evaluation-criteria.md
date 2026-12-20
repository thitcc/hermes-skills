# Evidence and decision rules

Start with the local gap. Check licensing, provenance, non-negotiable safety and compatibility first. Use weights to guide discussion of comparable finalists only, not an automatic score or a way around vetoes. Record strong/mixed/weak/unknown plus evidence; unknown is not zero. If the user requests scores disclose assumptions and missing evidence. Avoid numerical precision without measurements.

| Weight | Criterion | Evidence |
|---:|---|---|
| 25% | Utility | Fits the actual task and expected output, including edge cases. |
| 20% | Technical quality | Correct procedure, usable examples, tests, failure handling, consistency with stated practices. |
| 20% | Security | Credible effects, controls and residual risk from the checklist. Critical never compensated. |
| 15% | Compatibility | Native tools, host, costs, permissions, project rules and dependencies. |
| 10% | Incremental gain | What improves beyond the closest enabled alternative; cost of duplicated triggers. |
| 5% | Maintenance | Relevant changes, issue response, version drift, license and ownership. |
| 5% | Reputation/adoption | Publisher identity, installs, repo stars as context only. No minimum. |

**Decision** — select one primary action; alternatives only if conditions change:
- **Use existing** if the local capability suffices. Optional is not enabled.
- **Install** only for a useful, compatible, low residual risk, fully reviewed candidate (level ≥3); recommendation only, approval separate.
- **Adapt** if a specific, legally permissible change would make an otherwise useful candidate fit. Review the derivative separately.
- **Incorporate** only the missing method into an existing skill if license and attribution allow it. Do not import unknown code or prohibited behavior.
- **Create** if a repeated, material gap remains and no suitable solution survives a reasonable search. Do not invent a gap to justify adding a skill.
- **Discard** if redundant, unsafe, disallowed, unverified for adoption or not worth its costs. State what would change the decision.

Distinguish revision-specific proof from interpretation. A skill with no scripts may still issue dangerous instructions. A project with tests may lack tests for this skill. Cite stable links and do not present a static comparison as measured improvement.
