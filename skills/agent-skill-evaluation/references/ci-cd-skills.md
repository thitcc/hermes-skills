# CI/CD agent skills — unverified leads

Historical discovery notes only. No pinned evidence or observation dates were retained. Treat all descriptions, rankings, authorship, license and quality claims below as hypotheses. Verify the exact current package and cite its revision before relying on any entry.

## Generative / template writers

- `addyosmani/agent-skills` → `ci-cd-and-automation` (MIT). Strongest on
  pipeline design: quality gates, optimization order once CI passes 10 min,
  deploy preview/feature-flag/rollback, branch protection, feeding CI
  failures back to agents. Weak on hardening: examples use tag pins, no
  permissions/OIDC guidance.
- `wshobson/agents` → `cicd-automation` plugin: `github-actions-templates`,
  `deployment-pipeline-design`, `gitlab-ci-patterns`, `secrets-management`.
  Broadest multi-provider coverage (Docker, K8s, Trivy/Snyk, reusable
  workflows, approval gates) but templates can lag current action majors
  and recommend version tags rather than SHAs.
- `alirezarezvani/claude-skills` → `ci-cd-pipeline-builder`. The only one
  with deterministic scripts (`stack_detector.py`, `pipeline_generator.py`)
  producing GitHub/GitLab starter YAML from detected stack.
- `agents-inc/skills` → `infra-ci-cd-github-actions`, `infra-ci-cd-docker`.
  Monorepo affected detection, remote cache, OIDC, SLSA attestation;
  small repo.
- `SkillMedev/devops-platform-engineer` → `github-actions`. Sharpest prose on
  performance budgets (PR feedback under 10 min, cache hit above 90%,
  sharding, no unnecessary `needs`) and security posture; tiny/zero-star
  repo — review source before trusting.
- `samber/cc-skills-golang` → `golang-continuous-integration` (Go: race,
  govulncheck, gosec, GoReleaser, Docker, Dependabot).
- `google/skills` → `google-cicd-pipeline-design` / `-deploy` /
  `-release-orchestration` (GCP-specific).
- `github/awesome-copilot` → `create-github-action-workflow-specification`;
  the cc-devops-skills marketplace has generator+validator pairs for Azure
  Pipelines, GitLab CI and Jenkinsfile.

## Static auditors

- `superagent-ai/skills` → `ci-cd-security`. Reads workflow YAML and reports
  by severity, encoding Astral/OpenSSF/GitHub Security Lab/Chainguard/zizmor
  consensus: dangerous triggers (`pull_request_target`, `workflow_run`),
  missing/least-privilege `permissions`, SHA pinning, template injection,
  untrusted checkout, cache poisoning. Audit tool, not a generator.

## Diagnostic / hybrid skill+scripts

- `starslingdev/skills` (MIT) → `ci-speedup`, `ci-score`, `ci-secure`, plus
  paid `sling`.
  - `ci-speedup`: reads the repo's real Actions run history with `gh`
    (jobs, timings, logs, branch protection/rulesets), reconstructs the
    merge-gating criteria path, finds the long-pole required check, drills
    to the root-cause step, and ranks findings by measured developer
    wall-clock and runner-minutes. Detection, ranking and numbers are
    deterministic Python scripts over a catalog of OPT patterns; the LLM is
    used only to gap-fill unmatched logs. It does NOT prescribe fixes: each
    finding ships a ready-to-paste prompt for the coding agent that sees
    the code, logs and git history. GitHub Actions only; needs authenticated
    `gh`, Python 3.9+ and PyYAML; needs existing run history (useless on a
    brand-new repo); large install footprint for a skill.
  - `ci-score`: offline grading of CI config against best practices with a
    ranked fix per gap.
  - `ci-secure`: security/posture audit; `gh` unlocks extra checks.

## Composing them

- New repo: generator + `ci-cd-security` (or ci-secure) pass.
- Existing slow repo: `ci-speedup` to measure the bottleneck first, then a
  generator to redraw only what it flagged, a security audit, and
  `ci-score` for a config grade.
- Verify the result in CI with `actionlint` and `zizmor`.
