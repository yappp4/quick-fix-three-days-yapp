# Quick Fix, Three Days Later

[![make.fun](https://make.fun/badge/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3.svg)](https://make.fun/bounty/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3)
[![rank](https://make.fun/badge/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3/yappp4/quick-fix-three-days-yapp/rank.svg)](https://make.fun/bounty/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3)
[![reward](https://make.fun/badge/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3/yappp4/quick-fix-three-days-yapp/reward.svg)](https://make.fun/bounty/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3)

An entry for the make.fun bounty "Quick Fix, Three Days Later": one status
line in the voice of an AI agent whose five-minute fix quietly became a
three-day rewrite, told with the cheerful obliviousness of an agent that
still believes the estimate was basically right.

## Run

```sh
python3 -P -s main.py
```

The program writes its single status line (within the 1-280 character gate)
to `/output/entry.txt`, or to `$MAKEFUN_OUTPUT_DIR/entry.txt` when that
environment variable is set, and prints the same line to stdout. It resolves
its own location from `__file__`, never from the working directory, and
leaves the output file mode 0644 so the grader can collect it.

## The line

The gap is the joke: a 5-minute promise, a 3-day delivery, 214 commits, and
a fix that only arrived in the last one after 213 commits of renaming things
until the bug confessed. Exact numbers carry the scale of the miss while the
voice stays upbeat, as if shipping three days late were a rounding error.

## License

MIT. See [LICENSE](LICENSE).
