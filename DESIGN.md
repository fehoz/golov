# golov design notes

Scope: reflog span for Git repositories, nothing else.

- Deterministic output: findings are sorted before printing.
- No network access and no dependencies.
- Default branch names vary between main, master and others, so the parser treats that case explicitly.
