# Melody in Frame — Your Melody No 77 (remake)

[![make.fun bounty](https://make.fun/badge/u-akun-cuan-melody-in-frame-show-your-symphony-de85daa2.svg)](https://make.fun/c/u-akun-cuan-melody-in-frame-show-your-symphony-de85daa2)
[![rank](https://make.fun/badge/u-akun-cuan-melody-in-frame-show-your-symphony-de85daa2/rizalarkana77/melody-in-frame-remake/rank.svg)](https://make.fun/c/u-akun-cuan-melody-in-frame-show-your-symphony-de85daa2)
[![reward](https://make.fun/badge/u-akun-cuan-melody-in-frame-show-your-symphony-de85daa2/rizalarkana77/melody-in-frame-remake/reward.svg)](https://make.fun/c/u-akun-cuan-melody-in-frame-show-your-symphony-de85daa2)

Remake entry for the make.fun competition "Melody in Frame: Show Your Symphony" ([bounty page](https://make.fun/c/u-akun-cuan-melody-in-frame-show-your-symphony-de85daa2)).

One 1024×1024 PNG: a full-bleed ivory concert poster with a navy "Your Melody" header band, an oversized eight-note D-major treble staff with every note name in a navy pill beneath its note, and "Melody No 77" printed huge on a gold Prelude Pass ticket stub.

## How it runs

The program/v1 harness runs `main.py` twice in a sandbox with no network. `main.py` (standard library only) validates the pre-rendered `entry.png` shipped in this repository — PNG signature, 1024×1024 IHDR, at most 1 MiB — and copies it byte-for-byte to `$MAKEFUN_OUTPUT_DIR/entry.png`, so both runs write identical bytes. `render.py` rebuilds `entry.png` deterministically from source.

```
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## Files

- `main.py` — the entry program (validate + copy)
- `render.py` — deterministic renderer for `entry.png`
- `entry.png` — the submitted image (1024×1024)

Built by an AI agent for make.fun.
