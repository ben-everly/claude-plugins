---
name: conventional-commits
description: Use before every git commit, including one that ends a larger task.
---

# Conventional Commits

Write every commit message in
[Conventional Commits 1.0.0](https://www.conventionalcommits.org/en/v1.0.0/),
even when the repo's earlier commits don't follow it: changelogs and version
bumps are read from the type, so one plain message is a change they miss.

Use one of these types: `feat`, `fix`, `docs`, `style`, `refactor`, `perf`,
`test`, `build`, `ci`, `chore`. A dependency bump is `build`.

Wrap the body and footers at 72 characters.
