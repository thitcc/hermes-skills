# Rust

Use idiomatic rustdoc: /// for items and //! for containing modules. Summarize caller-visible behavior, ownership or borrowing consequences not evident from types, relevant failure modes and non-obvious invariants. Use Errors, Panics or Safety sections only where justified. Preserve attributes, doctests, intra-doc links, cfg gates and safety explanations. Do not introduce unsafe code or change types for documentation. Rustdoc becomes metadata; compare non-doc tokens and verify doctests where appropriate.
