# Go

Put an idiomatic sentence directly above an exported declaration, starting with its name. Explain the contract rather than the algorithm. Cover relevant units, boundaries and error results. For stateful types, state zero-value behavior and concurrency or copying limits when verified. A type-level guarantee need not be repeated on each method. Combine a unit and its external reason in one sentence if they describe the same constraint. Preserve build, compiler and generation directives and their position. Never infer goroutine safety from a name.
