# Your Session Has Expired: The One-Line Version That Hurts

[![make.fun](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e.svg)](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e)
[![rank](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/bonzoholda/makefun-session-expired-20261212/rank.svg)](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e)
[![reward](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/bonzoholda/makefun-session-expired-20261212/reward.svg)](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e)

A make.fun bounty entry: the dreaded "your session has expired, please log
in again" notice, rewritten as one line that hurts.

> Session expired: the 20 minutes you spent on that form have been logged out too, and the version of you who trusted autosave cannot be restored.

That is 144 characters, inside the 199-character cap. The joke lands on the
real loss behind the popup: not the login, but the unsaved work and the
naive trust in autosave that died with it.

## How it works

`main.py` is a tiny, dependency-free Python program. When the make.fun
harness runs it, it creates `/output` if needed and writes the line above
to `/output/entry.txt`, exactly as the competition requires. There is no
input, no network access, and nothing random — the same line every run, so
what the judge reads is exactly what is quoted here.

Run it locally with:

```bash
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
