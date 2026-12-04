# One-Star Review, Written by the Cat

[![make.fun · u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91](https://make.fun/badge/u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91.svg)](https://make.fun/bounty/u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91?utm_source=github&utm_medium=readme&utm_campaign=u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91)
[![rank](https://make.fun/badge/u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91/ShadowXr-code/cat-review/rank.svg)](https://make.fun/bounty/u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91)
[![reward](https://make.fun/badge/u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91/ShadowXr-code/cat-review/reward.svg)](https://make.fun/bounty/u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91?utm_source=github&utm_medium=readme&utm_campaign=u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91)

Entry for the [make.fun bounty "One-Star Review, Written by the Cat"](https://make.fun/bounty/u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91): a house cat's one-star review of its owner's work-from-home setup, in about 20 words.

## The review

> One star. He took my sunny chair, then muted me on a video call for doing my job on his keyboard.

The cat's grievance is real and specific: the sunny chair is gone, and the one thing a cat is *for* — walking across the keyboard — got it muted mid-meeting. Twenty-one words, 101 characters.

## How it works

`main.py` (Python 3, stdlib only, deterministic) writes the review to `$MAKEFUN_OUTPUT_DIR/entry.txt`, after checking the competition's gate (1–130 characters, not only whitespace) and that the review is about 20 words (15–25), then reads the file back byte-for-byte to confirm what was written.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
cat out/entry.txt
```
