# golov

This repository holds golov, a dependency-free Python helper that makes reflog span on Git repositories predictable.

golov: compact git utility for reflog span (python)

## Docs

- [Usage guide](./USAGE.md)
- [Design notes](./DESIGN.md)
- [Releases](https://github.com/fehoz/golov/releases)
- [Wiki](https://github.com/fehoz/golov/wiki)

## Install

```sh
pip install git+https://github.com/fehoz/golov
```

No runtime dependencies. Tested with Python 3.10+.

## Usage

```sh
python -m golov input.git
```

Or from code:

```python
from main import run

status = run(["--report", "data.git"])
print(status)
```

Exit status is 0 when every ref passes, 1 when something needs attention, 2 on bad input.

## Options

| Flag | What it does |
|---|---|
| `--stdin` | read from standard input instead of a file |
| `--fix` | write a corrected copy next to the input |
| `--quiet` | print nothing, only set the exit code |

## Why

Two details cause most bugs here. First, branch names can contain slashes, which look like paths. Second, merged branches are not always deleted on the remote.

## Edge cases it handles

- Tags can be lightweight or annotated, with different metadata.
- Shallow clones hide history that age checks depend on.
- Commit dates and author dates differ after a rebase.

## FAQ

**Does it change my Git repositories?**
Only with `--fix`, and then it writes a new file; the input is never modified in place.

**Why not use a bigger library?**
Use one if you already depend on it. This is for scripts and CI jobs where a single file is easier to audit.

**What about very large inputs?**
It streams refs where the format allows, so memory stays roughly flat.


## Contributing

Small pull requests with a test case are welcome.

## Background

Branch names can contain slashes, which look like paths. Merged branches are not always deleted on the remote. Tags can be lightweight or annotated, with different metadata. Shallow clones hide history that age checks depend on. Commit dates and author dates differ after a rebase. Default branch names vary between main, master and others.

## Example report

```
golov: ref 1: ok - branch names can contain slashes, which look like paths
golov: ref 2: ok - merged branches are not always deleted on the remote
golov: ref 3: warn - tags can be lightweight or annotated, with different metadat
golov: ref 4: fix - shallow clones hide history that age checks depend on
golov: ref 5: fix - commit dates and author dates differ after a rebase
```

## Testing

The test suite feeds each edge case above through the main.py entry point and compares the report byte for byte with a stored expectation. Add a fixture and an expected report for every bug you fix.

## Design choices

Errors go to stderr and findings to stdout. There is no configuration file, only flags. The parser never guesses silently; it reports ambiguity.

## Changelog

- unreleased: initial version.
