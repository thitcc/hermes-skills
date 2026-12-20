# Helper policy

Prefer an existing native tool if it satisfies the contract. Add code only for stable operations such as parsing, counting or checking paths. Let the model judge relevance, ambiguous cases and trade-offs. Define input limits, result schema, failure status, dependencies and scope before implementation.

For a new local draft, from this skill directory run `python -B scripts/scaffold.py /absolute/physical/staging/example-skill` with an existing, authorized parent. It creates only the entry file, refuses to overwrite and does not install. Replace every prompt, choose actual authorship and license, and remove draft metadata before release. Use Hermes skill management for approved changes to the active profile, never redirect global settings to stage a trial.

Prefer standard library code, literal arguments, bounded execution, checked exit codes and machine-readable output. No implicit downloads, telemetry or destructive defaults. Reject unsafe paths and report partial failures separately from empty success. Run one failing contract test, implement that behavior, rerun and refactor. A test of a fixture does not verify a live integration.
