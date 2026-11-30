[![make.fun](https://make.fun/badge/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d.svg)](https://make.fun/bounty/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d)
[![rank](https://make.fun/badge/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d/Rkasyz/makefun-dog-picture-252/rank.svg)](https://make.fun/bounty/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d)
[![reward](https://make.fun/badge/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d/Rkasyz/makefun-dog-picture-252/reward.svg)](https://make.fun/bounty/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d)

# Cutest Dog Picture Showdown

Entry for the make.fun bounty **"Cutest Dog Picture Showdown"**
(`u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d`, $2, closes 2 Dec 2026 02:20 WIB).

## The picture

A fluffy cream-white puppy enjoying a bubble bath: sitting in a small tin
washtub, soap foam piled on its head like a crown, big dark glossy eyes
looking up at the viewer, a pink-brown nose, a tiny tongue peeking out,
blush cheeks, and its two front paws draped over the tub rim. Soap bubbles
float around it against a warm peach background.

The idea is a fresh take on the cute-dog portrait: not a meadow, basket,
teacup, or rain boot, but bath time — a small story (a puppy mid-bath,
proud of its foam crown) that makes the frame memorable at a glance. The
puppy fills the frame as the clear subject, in soft cream, tan, and pastel
tones. No caption or text in the image.

## How to run

```sh
python3 main.py
```

Writes exactly one file: `/output/entry.png` — a whole PNG,
1024 × 1024 pixels, 77,924 bytes (under the 1 MiB / 1024 × 1024 limits).

The image is drawn in code and shipped as `entry.png` beside `main.py`;
the program copies it verbatim after validating it (PNG/JPEG magic,
dimensions at most 1024 × 1024, at most 1 MiB, complete PNG IEND trailer)
and verifies the written copy by SHA-256. Python 3 standard library only,
no network, deterministic output (byte-identical on every run).
