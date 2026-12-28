# Hermes skills

Three independent community skills for Hermes. Choose the one you need and install it directly from GitHub.

## Choose one skill

| GitHub identifier | Use it to | Files and review |
| --- | --- | --- |
| `thitcc/hermes-skills/skills/agent-skill-evaluation` | Check local capabilities and compare candidates before installing anything. | [Files](skills/agent-skill-evaluation/) · [Review 2.0.3](evaluations/agent-skill-evaluation/2.0.3.md) |
| `thitcc/hermes-skills/skills/agent-skill-creation` | Create or refactor a skill, starting with a failing example. | [Files](skills/agent-skill-creation/) · [Review 1.0.0](evaluations/agent-skill-creation/1.0.0.md) |
| `thitcc/hermes-skills/skills/code-documentation` | **Manual pilot.** Check a source contract on request or when project rules require it. | [Files](skills/code-documentation/) · [Limitations 0.3.1](evaluations/code-documentation/0.3.1.md) |

## Install one skill from GitHub

Preview `agent-skill-evaluation` in the Hermes profile you want to use. To try another skill, use its full identifier in both commands, including `skills/`. You don’t need to clone the repository or add a tap.

```sh
hermes skills inspect thitcc/hermes-skills/skills/agent-skill-evaluation
```

Check for `Source: github`, `Trust: community` and the exact identifier above. The preview can be incomplete. Follow the **Files** link to review the full package, including scripts. The ID tracks the default branch, so the files can change between inspection and installation.

If the package fits your needs, review the scan before confirming installation:

```sh
hermes skills install thitcc/hermes-skills/skills/agent-skill-evaluation
```

<details>
<summary>Verify the installed files before use</summary>

Find the skill’s `metadata.source_revision` in `skills/.hub/lock.json` under your Hermes profile. Open that commit on GitHub and compare the installed file paths and SHA-256 hashes with the matching manifest:

- Creation: `reviewed_files` under `skills/agent-skill-creation/` in the [original review](evaluations/final-review.json).
- Evaluation: [2.0.3 manifest](evaluations/agent-skill-evaluation/2.0.3.json), with paths relative to the skill directory.
- Documentation: [pilot manifest](evaluations/code-documentation/0.3.1.json), with paths relative to the skill directory.

If the revision is missing or the files differ, stop and verify the source. [Report unexpected differences privately](SECURITY.md).

</details>

### Try a local evaluation

In a new chat, ask:

> Use agent-skill-evaluation. I need to rewrite release notes in plain English. Check only my enabled skills. Which one would you use and why? Don’t search online, install anything or edit files.

Example decision: **Use existing** if an enabled editor already rewrites technical text in plain English and preserves the facts. Otherwise, identify the missing capability before searching elsewhere.

### Check, update or remove one skill

After installation, use the **local name**. Keep the name on `check` and `update` to avoid acting on other skills.

```sh
hermes skills list --source hub
hermes skills check agent-skill-evaluation
```

`check` looks for upstream changes. It does not verify local file integrity. Back up your edits before updating or removing a skill.

- After reviewing the changes on GitHub, run `hermes skills update agent-skill-evaluation` to apply them.
- To delete the installed copy, run `hermes skills uninstall agent-skill-evaluation`.

<details>
<summary>Optional: search from the Hermes CLI</summary>

A tap registers the repository as a search source in your profile. Use public keywords because searches can leave your machine.

```sh
hermes skills tap add thitcc/hermes-skills
hermes skills tap list
hermes skills search agent-skill-evaluation --source github --json
```

Default search can miss personal taps. `--source github` can return other publishers or no results if GitHub limits requests. Match the full `identifier` against the table. If search misses a skill, try `inspect` with its full ID when GitHub is available.

`hermes skills tap remove thitcc/hermes-skills` removes the search source, not the installed skills.

</details>

## Try the documentation pilot

Start with a review, not an automatic edit. Supply the entry and just the relevant language guide alongside a trusted snippet. Ask for a documented claim that contradicts the code, its location and the smallest correction. Review the diff before accepting changes, including behavior outside the requested boundary.

For a policy shared across modules, keep the decision in the project rather than in the skill. The [project knowledge example](examples/project-knowledge/README.md) includes a short index, a decision template and an offline Go example. It works without installing a skill.

## Verify locally

Use Python 3.11 or newer with PyYAML installed. Run from the repository root:

```sh
python -B tests/run.py
```

The suite checks each package against its review manifest before running helper tests and validators. It also checks local README links. Matching hashes confirm consistency, not approval: review any change to a package and its manifest together.

For the Go example, run `go test -count=1 ./...` and `go vet ./...` from `examples/project-knowledge/`. Check formatting with `gofmt -l .` (expect no output).

GitHub Actions downloads the tools and PyYAML during setup, then runs the Python and Go checks without network access. The checks do not install skills, contact registries or rerun model experiments. Live discovery requires Hermes and permission to share public search terms. Use the authoring helpers only with trusted drafts in a private workspace.

## Review policy

Only the directories in `skills/` are runtime packages. Keep development tests and redacted [evaluation evidence](evaluations/README.md) outside the packages, except for diagnostics needed by installed skills. Never replace an entire Hermes profile with this repository.

Require an independent evaluation and owner approval for each version before admission. The [original review](evaluations/final-review.json) covers creation 1.0.0 and evaluation 2.0.2. See the [evidence index](evaluations/README.md) for the current manifests. Repository inclusion does not authorize automatic installation. Changes to a package require fresh review.

## License

These skills are free to use under the [MIT License](LICENSE). Individual installs omit the repository’s `LICENSE`. If you redistribute a skill, include the full license and copyright notice from the same commit.
