# Evidence

[Skill evaluation 2.0.3](agent-skill-evaluation/2.0.3.md): search compatibility, independent review and [file digests](agent-skill-evaluation/2.0.3.json).

[Source documentation pilot](code-documentation/0.3.1.md): separate scope, limitations and [file digests](code-documentation/0.3.1.json). The checks for this pilot do not rerun model inference.

## Original authoring and evaluation review

Review scope: the two original candidate package trees only. `final-review.json` records the reviewer verdict plus a SHA-256 per input file; `routing.json` tests a restricted index, not live activation. `activation.json` preserves observed skill names and optional file paths for four local read-only requests (authoring, evaluation, ordinary output and complex refactor). `none` means neither of these two candidates, not all unrelated skills. The fourth case was recorded after the independent review. `baseline.json` and `treatment.json` contain public synthetic input and model answers, not private reasoning. The controlled prompt was: “Text-only synthetic exercise. Do not use any tools, delegate, change files or ask for input. Answer in English within 190 words.” The treatment added the authoring entry before the same exercise. One matched final pair, no third-party model tooling or external code. No content below is release approval.
