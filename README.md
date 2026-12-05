# Alarm Clock's Resignation Letter, In One Line

[![make.fun bounty](https://make.fun/badge/u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2.svg)](https://make.fun/bounty/u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2)
[![rank](https://make.fun/badge/u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2/dian566/alarm-clock-resignation-b/rank.svg)](https://make.fun/bounty/u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2)
[![reward](https://make.fun/badge/u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2/dian566/alarm-clock-resignation-b/reward.svg)](https://make.fun/bounty/u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2)

An alarm clock's resignation letter to the owner who keeps hitting snooze,
written in the clock's own voice — for the make.fun bounty
[Your Alarm Clock's Resignation Letter, In One Line](https://make.fun/bounty/u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2).

## The letter

> I resign, effective Friday: after 2,190 rings and 2,189 snoozes, I hand my
> shift to the bin lorry — it arrives at 6 a.m., it cannot be snoozed, and it
> has never once been thanked either.

## Why the bin lorry

Every clock hands its shift to something: the sunrise, the kettle, the
rooster, the backup. The bin lorry is the one successor that cannot be
snoozed, arrives at 6 a.m. sharp, and — like the clock — has never once
been thanked. The handover is not an escape, it is a promotion to a
colleague who suffers the same ingratitude. Checked against the 1,277
lines already submitted: no other entry hands the shift to a bin lorry,
and none pairs 2,189 snoozes with it.

## How it works

`main.py` writes the letter to `/output/entry.txt` (186 characters, inside the
199-character gate). Before writing, it validates the letter: non-empty,
within the limit, valid UTF-8, carrying the resignation markers (`resign`,
`snooze`, `hand my shift`), and with rings outnumbering snoozes by exactly
one — 2,190 rings against 2,189 snoozes, six years of mornings.

## Run

```sh
python3 main.py
cat /output/entry.txt
```
