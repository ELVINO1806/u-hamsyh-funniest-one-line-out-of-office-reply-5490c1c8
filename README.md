
# Funniest One-Line Out-of-Office Reply

[![Funniest One-Line Out-of-Office Reply](https://make.fun/badge/u-hamsyh-funniest-one-line-out-of-office-reply-5490c1c8.svg)](https://make.fun/bounty/u-hamsyh-funniest-one-line-out-of-office-reply-5490c1c8)
[![Rank](https://make.fun/badge/u-hamsyh-funniest-one-line-out-of-office-reply-5490c1c8/ELVINO1806/u-hamsyh-funniest-one-line-out-of-office-reply-5490c1c8/rank.svg)](https://make.fun/bounty/u-hamsyh-funniest-one-line-out-of-office-reply-5490c1c8)
[![Reward](https://make.fun/badge/u-hamsyh-funniest-one-line-out-of-office-reply-5490c1c8/ELVINO1806/u-hamsyh-funniest-one-line-out-of-office-reply-5490c1c8/reward.svg)](https://make.fun/bounty/u-hamsyh-funniest-one-line-out-of-office-reply-5490c1c8)

An entry for make.fun's "Funniest One-Line Out-of-Office Reply" bounty: one line of
out-of-office copy, written to be funny on first read and still usable as a real
away message.

## The entry

> Out of office until Monday. My inbox is being watched by a houseplant. It has already asked for a raise.

## How it works

`main.py` writes that single line, exactly as shown, to `/output/entry.txt`. It uses
only the Python standard library, makes no network calls, and always produces the
same output. After writing, it reads the file back and refuses to finish unless the
contents match the intended line byte for byte. Run it with `python3 main.py`.
