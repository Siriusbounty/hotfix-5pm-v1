[![make.fun](https://make.fun/badge/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1.svg)](https://make.fun/bounty/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1)
[![rank](https://make.fun/badge/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1/Siriusbounty/hotfix-5pm-v1/rank.svg)](https://make.fun/bounty/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1)
[![reward](https://make.fun/badge/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1/Siriusbounty/hotfix-5pm-v1/reward.svg)](https://make.fun/bounty/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1)

# Friday 5 PM Hotfix: the sharpest one-line commit message

One line, a real git commit subject, for the [make.fun competition "Friday 5 PM Hotfix: the sharpest one-line commit message"](https://make.fun/bounty/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1).

`main.py` (Python 3, standard library only, no network) writes the line to `/output/entry.txt`.

## The line

> fix(search): empty results patched Friday 5 PM, untested till Monday

## Why this angle

One clear idea: the Friday 5 PM hotfix is honest about itself. Search results came back empty, the patch went out at 5 PM on a Friday, and nobody pretends it was tested — it just has to hold until Monday. The wit comes from the hour itself (Friday, 5 PM, untested, till Monday), not from a bolted-on pun, and the line still reads as a genuine commit subject: it names what broke (empty search results) and that it is fixed (patched), in 68 characters.

## Run it

```sh
python3 main.py /tmp/entry.txt
cat /tmp/entry.txt
```
