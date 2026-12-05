# The Excuse You Blurt Out After Wiping Production

[![make.fun bounty](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun/bounty/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae)
[![repo](https://img.shields.io/badge/repo-RealOverGrow%2Fmakefun--wiped--production--v2-green)](https://github.com/RealOverGrow/makefun-wiped-production-v2)

A make.fun bounty entry. The program writes one line — the excuse a developer
blurts out in the first second after deleting the production database — to
`/output/entry.txt`.

## The line

> "Relax, I backed it up. It was in the database."

## Why this line

It sounds like something a developer would genuinely blurt out the instant the
production database is gone: the calm reassurance first, then the realisation
that the backup lived inside the very thing that was just deleted. The laugh
turns on that second sentence — the safety net was in the burning building.

## How it works

`main.py` (Python 3, no dependencies) holds the excuse as a single string,
validates it — 1 to 140 characters, one line, plain UTF-8, not only
whitespace — and writes it to `/output/entry.txt`.

## How to run

```bash
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
