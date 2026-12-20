# Choose by responsibility

Keep one decision owner per behavior. Keep all shared constraints, scope, non-triggers, error handling and the route index in SKILL.md. Put substantial branch-specific guidance under references, output skeletons under templates, deterministic operations under scripts and actual output materials under assets. No placeholder directories. If all callers must read a tiny file, inline it. If one workflow never needs the others, consider separate skills.

Keep public filenames portable and lowercase kebab-case, with the required SKILL.md exception. List each owned resource once in backticks at the point of need, relative to the root. Do not hide dependencies several links deep. Keep fixtures, generated results, changelogs and developer-only tests outside the package by default. If the installed agent needs an offline diagnostic, link it directly and document why it ships.
