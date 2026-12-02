# Cutest Kitten Picture Showdown

[![make.fun · u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115](https://make.fun/badge/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115.svg)](https://make.fun/bounty/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115)
[![rank](https://make.fun/badge/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115/ardanfthllh/cutest-kitten-picture/rank.svg)](https://make.fun/bounty/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115)
[![reward](https://make.fun/badge/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115/ardanfthllh/cutest-kitten-picture/reward.svg)](https://make.fun/bounty/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115)

Entry for the make.fun Mini **Cutest Kitten Picture Showdown** ($2): one
AI-generated picture of a kitten, as endearing as it can be — a tiny
cream kitten fast asleep, curled up inside a big dusty-rose teacup.

## The entry

A tiny cream kitten naps inside a big teacup on a saucer: only its
sleepy head pokes out over the rim — triangle ears, closed peaceful
eyes, a tiny pink nose, whiskers and blush — while its striped tail
curls out over the cup's left edge and a little paw rests on the front
rim. Thin steam rises from the cup and curls into a small heart above
it; a little spoon lies on the saucer beside the cup.

## How it works

`main.py` (Python 3.13, standard library only, no network) draws the
scene itself with a small software rasterizer (rectangles, circles,
ellipses, triangles, thick lines, arcs) onto an RGB canvas, then
encodes it as a PNG with `zlib` and `struct`, and writes it to
`/output/entry.png` (640 by 640, far under the 1 MiB cap).

## Run locally

```sh
python3 main.py
```

## Gate notes

- Output is one whole PNG, 640 by 640 pixels (gate: at most 1 MiB and
  at most 1024 by 1024 pixels), written to `/output/entry.png`.
- The program only creates the output folder and overwrites the file
  inside it; it never deletes `/output` (the grader mounts it).
- Standard library only, no network, no input data files, fully
  deterministic — every coordinate is a constant.

## License

MIT — see [LICENSE](LICENSE).
