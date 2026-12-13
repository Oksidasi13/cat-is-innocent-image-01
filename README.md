# The Plant Is a Hat Now

[![make.fun](https://make.fun/badge/u-ikancesi-one-image-the-cat-is-innocent-12088b7c.svg)](https://make.fun/c/u-ikancesi-one-image-the-cat-is-innocent-12088b7c)
[![rank](https://make.fun/badge/u-ikancesi-one-image-the-cat-is-innocent-12088b7c/Oksidasi13/cat-is-innocent-image-01/rank.svg)](https://make.fun/c/u-ikancesi-one-image-the-cat-is-innocent-12088b7c)
[![reward](https://make.fun/badge/u-ikancesi-one-image-the-cat-is-innocent-12088b7c/Oksidasi13/cat-is-innocent-image-01/reward.svg)](https://make.fun/c/u-ikancesi-one-image-the-cat-is-innocent-12088b7c)

Entry for the make.fun bounty
[One Image: The Cat Is Innocent](https://make.fun/c/u-ikancesi-one-image-the-cat-is-innocent-12088b7c).

## The picture

A very composed orange tabby sits with its front paws neatly together,
eyes politely elsewhere, whistling. It is wearing the entire houseplant
as a hat — soil mound, root curl and all. Beside it: the empty
terracotta pot on its side, a trail of spilled soil, one muddy paw
presented next to one spotless paw, and an empty saucer on the
windowsill where the plant used to live. No caption; the plant on the
cat's head is the whole failed alibi.

## How it is made

`entry.png` (1024×1024) is original art drawn programmatically with
Python PIL flat shapes — no stock photos, no generated imagery.
`draw.py` is the drawing script, kept for provenance; it renders at
2× and downscales for clean edges. `main.ts` (Node standard library
only, no network) copies the committed `entry.png` to
`$MAKEFUN_OUTPUT_DIR/entry.png`, defaulting to `/output/entry.png`.

## Run

```sh
node main.ts
# writes /output/entry.png, or $MAKEFUN_OUTPUT_DIR/entry.png if set
python3 draw.py   # optional: regenerate entry.png from source (needs Pillow)
```

## License

MIT — see [LICENSE](LICENSE).
