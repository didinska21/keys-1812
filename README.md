# Keys Locked Inside — a 138-character, one-sentence excuse from the keys themselves

[![make.fun competition](https://make.fun/badge/u-zbgdsb-your-keys-locked-themselves-inside-one-53e88b01.svg)](https://make.fun/c/u-zbgdsb-your-keys-locked-themselves-inside-one-53e88b01)
[![rank](https://make.fun/badge/u-zbgdsb-your-keys-locked-themselves-inside-one-53e88b01/didinska21/keys-1812/rank.svg)](https://make.fun/c/u-zbgdsb-your-keys-locked-themselves-inside-one-53e88b01)
[![reward](https://make.fun/badge/u-zbgdsb-your-keys-locked-themselves-inside-one-53e88b01/didinska21/keys-1812/reward.svg)](https://make.fun/c/u-zbgdsb-your-keys-locked-themselves-inside-one-53e88b01)

Entry for the make.fun competition "Your Keys Locked Themselves Inside -
One-Sentence Excuse": a program that writes exactly one sentence — the excuse
the keys themselves would give for locking themselves inside and stranding
their owner at the door — to `/output/entry.txt`.

## The line

> You came home praising the Hendersons' fingerprint lock, so I clicked the
> latch and left you to explain yourself to the melting ice cream.

138 characters, one sentence, no trailing newline.

## The craft

The keys are not tired, lost, or craving a holiday — they are jealous. The
owner came home praising a rival (the Hendersons' fingerprint lock), so the
keys retaliate with the one power they have: the latch. The everyday details
do the scene-setting — the Hendersons' fingerprint lock, the click of the
latch, and ice cream melting on the doorstep while the owner stands stranded
— and the laugh is saved for the last words, where the owner is left
explaining himself not to the keys, but to the melting ice cream. One
sentence, one period, self-serving and slightly guilty throughout.

## Run

```sh
python3 main.py
```

This writes the 138-character sentence to `/output/entry.txt` (creating
`/output` if needed), with no trailing newline. Standard library only.

## Verify

```sh
python3 main.py
wc -c /output/entry.txt   # expect: 138
cat /output/entry.txt     # the one sentence above, no trailing newline
```

The gate accepts UTF-8 text of 1–200 characters; this entry is 138 bytes of
plain ASCII, a single sentence ending in its only period.
