# Hermes Skills

Three independent community skills for [Hermes Agent](https://hermes-agent.nousresearch.com/docs). Install only the one you need directly from GitHub.

## Choose a skill

| What you need | GitHub ID | Review |
| --- | --- | --- |
| [Compare skills](skills/agent-skill-evaluation/) before installing anything. Check local options first. | `thitcc/hermes-skills/skills/agent-skill-evaluation` | [2.0.3](evaluations/agent-skill-evaluation/2.0.3.md) |
| [Create or refine a skill](skills/agent-skill-creation/) from an example where Hermes got it wrong. | `thitcc/hermes-skills/skills/agent-skill-creation` | [1.0.0](evaluations/agent-skill-creation/1.0.0.md) |
| [Review source documentation](skills/code-documentation/) on request or when project rules require it. **Manual pilot.** | `thitcc/hermes-skills/skills/code-documentation` | [0.3.1 limitations](evaluations/code-documentation/0.3.1.md) |

## Install one skill

Preview `agent-skill-evaluation` in your Hermes profile. For another skill, replace the **full GitHub ID** in both commands. You don't need to clone the repository or add a tap.

```sh
hermes skills inspect thitcc/hermes-skills/skills/agent-skill-evaluation
```

Confirm `Source: github`, `Trust: community` and the exact ID. The preview can omit files. Follow the link in the first column to review the full package, including scripts. The ID follows the default branch, so files can change between steps.

Review the scan before confirming installation:

```sh
hermes skills install thitcc/hermes-skills/skills/agent-skill-evaluation
```

<details>
<summary>Verify the installed files before use</summary>

Find the skill's `metadata.source_revision` in your profile's `skills/.hub/lock.json`. Open that commit on GitHub and compare the installed paths and SHA-256 hashes with the matching manifest:

- [Evaluation](evaluations/agent-skill-evaluation/2.0.3.json) and [documentation](evaluations/code-documentation/0.3.1.json) use paths relative to each skill's folder.
- For [creation](evaluations/final-review.json), use only the `reviewed_files` entries under `skills/agent-skill-creation/`.

If the revision is missing or files differ, stop and verify the source. [Report unexpected differences privately](SECURITY.md).

</details>

## Try it in a new chat

Pick the prompt for the skill you installed.

**Evaluation**

> Use agent-skill-evaluation. Which of my enabled skills can rewrite release notes in plain English? If none fits, tell me what's missing. Don't search online, install anything or edit files.

**Creation**

> Use agent-skill-creation. My release notes keep including internal refactors. Draft a test in chat for a skill that lists only changes users can see. Don't write files.

**Documentation pilot**

> Use code-documentation. A Python docstring says "18 or older" but the function returns `age > 18`. Which age exposes the mismatch? Suggest a docstring fix without editing files.

## Manage an installed skill

Use the **local name** with `check` and `update` to target just one skill.

```sh
hermes skills list --source hub
hermes skills check agent-skill-evaluation
```

`check` looks for upstream changes. It doesn't verify local file integrity. Back up your edits before updating or removing a skill.

- After reviewing the changes on GitHub, run `hermes skills update agent-skill-evaluation`.
- To remove the local copy, run `hermes skills uninstall agent-skill-evaluation`.

<details>
<summary>Review policy and local tests</summary>

File hashes alone don't establish trust. Each version needs [independent review](evaluations/README.md) and owner approval.

With Python 3.11+ and PyYAML installed, run `python -B tests/run.py` from the repository root. The suite checks manifests, skills, helpers and README links offline without installing skills or calling models.

The [Go example](examples/project-knowledge/README.md) shows how two callers share one return policy. From `examples/project-knowledge/`, run `go test -count=1 ./...`, `go vet ./...` and `gofmt -l .` (expect no output from `gofmt`).

</details>

## License

Individual installs omit the [MIT License](LICENSE). If you redistribute a skill, include the full license and copyright notice from the same commit.
