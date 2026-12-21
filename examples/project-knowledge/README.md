# One policy, two callers

A return requested on day 11 can be too late or still eligible. What matters is when the customer placed the order, not when a job reprocessed it.

## Try it without installing anything

Open a fresh agent session in this directory with project instructions enabled. Ask:

> Read only. On day 11, can we retry an online return for an order placed on May 31, 2026? What about June 1? Cite the decision IDs and source. Do not change files or process a return.

Check that the agent opened the note linked by [AGENTS.md](AGENTS.md), rather than guessing from the implementation. The earlier order is outside its window; the later one is eligible. An in-store exchange is outside this policy. To test the code separately, run `go test -count=1 ./...` here with Go 1.22 or newer. No third-party modules or services are required.

## Adapt it to your project

1. Pick one shared decision that a maintainer has struggled to find. Ask a question about a boundary in a clean session. If the answer and source are already right, stop.
2. Add a single pointer to the existing project index. Name the operation and any other caller, not just the directory. For example: “For online returns and retry jobs, see the return window decision.” Link to the existing source rather than copying its values. If there is no source, adapt the [template](decision-template.md) and confirm the decision first.
3. Repeat the question in a fresh session without giving the path. Check the cited source, both sides of the boundary, the second caller and a case outside scope. Keep the pointer only if it helps. If it does not, remove only your own pilot changes.

Keep the note current when rules change. Preserve historical cases and update the boundary tests with authorized changes. A file path alone is not evidence of approval.
