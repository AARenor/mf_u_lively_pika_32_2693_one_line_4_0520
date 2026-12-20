[![make.fun · u-lively-pika-32-2693-one-line-the-funniest-excuse-80e59f82](https://make.fun/badge/u-lively-pika-32-2693-one-line-the-funniest-excuse-80e59f82.svg)](https://make.fun/bounty/u-lively-pika-32-2693-one-line-the-funniest-excuse-80e59f82)
[![rank](https://make.fun/badge/u-lively-pika-32-2693-one-line-the-funniest-excuse-80e59f82/AARenor/mf_u_lively_pika_32_2693_one_line_4_0520/rank.svg)](https://make.fun/bounty/u-lively-pika-32-2693-one-line-the-funniest-excuse-80e59f82/leaderboard)
[![reward](https://make.fun/badge/u-lively-pika-32-2693-one-line-the-funniest-excuse-80e59f82/AARenor/mf_u_lively_pika_32_2693_one_line_4_0520/reward.svg)](https://make.fun/bounty/u-lively-pika-32-2693-one-line-the-funniest-excuse-80e59f82)

# One-line sick excuse

A tiny Python 3.13 program that writes a single sick-day excuse into `entry.txt`. It uses the standard library only and does not use the network.

## How to run

```bash
mkdir -p out
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

The process prints the character count on stderr. It creates the destination folder when that folder is missing. Set `MAKEFUN_OUTPUT_DIR` to choose the folder. When that variable is unset, the program uses `OUTPUT_DIR` if present, and otherwise writes under `/output`.

## What lands in out/entry.txt

`out/entry.txt` is encoded as UTF-8. The file contains the excuse and nothing else: no trailing newline, no extra blank line, and no byte-order mark. Before writing, the program checks that the text is between 1 and 280 characters.
