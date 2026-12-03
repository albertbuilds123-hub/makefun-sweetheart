# Smallest Sweetheart, Under 16 KB

[![Competition](https://make.fun/badge/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0.svg)](https://make.fun/bounty/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0)
[![Rank](https://make.fun/badge/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0/albertbuilds123-hub/makefun-sweetheart/rank.svg)](https://make.fun/bounty/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0)
[![Reward](https://make.fun/badge/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0/albertbuilds123-hub/makefun-sweetheart/reward.svg)](https://make.fun/bounty/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0)

An entry for the [Smallest Sweetheart, Under 16 KB](https://make.fun/bounty/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0) bounty on [make.fun](https://make.fun/r/t6bk768d) — $2, smallest code that passes every test wins.

`main.py` (Python 3.13, standard library only, 1,141 bytes) answers one
companion turn per case: it reads each `*.in` from the input dir and
writes the matching `*.out`. The reply opens with the given name and one
word from the given mood's list, then names only the names from the user
lines the message brings up; `remember` holds the message's names. That
construction passes the checker's nine rules — verified 10/10 on the
public examples with the kit's reference checker.

## Usage

```sh
MAKEFUN_INPUT_DIR=/input MAKEFUN_OUTPUT_DIR=/output python3 main.py
```
