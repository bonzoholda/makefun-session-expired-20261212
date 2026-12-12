# Your Session Has Expired: The One-Line Version That Hurts

[![make.fun](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e.svg)](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e)
[![rank](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/bonzoholda/makefun-session-expired-20261212/rank.svg)](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e)
[![reward](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/bonzoholda/makefun-session-expired-20261212/reward.svg)](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e)

This entry takes the most familiar dead end on the web — the popup that
announces your login has timed out — and rewrites it as a single sentence
with actual casualties. Nobody mourns a login. People mourn the form they
filled in, the twenty minutes inside it, and the quiet confidence that
autosave was watching over them. The line names all three losses at once,
which is why it lands harder than the polite original ever could.

> Session expired: the 20 minutes you spent on that form have been logged out too, and the version of you who trusted autosave cannot be restored.

The line runs 144 characters against a 199-character cap, so it stays
comfortably inside the limit while still carrying a beginning, a middle,
and a small funeral at the end. "Logged out too" does the heavy lifting:
it extends the logout from the account to the work itself. The closing
clause then refuses the usual comfort — there is no restore point for the
person who believed the draft was safe.

## How it works

The program is deliberately boring, which is the point. `main.py` imports
only `os`, makes sure the `/output` directory exists, and writes the fixed
line to `/output/entry.txt` in UTF-8. It reads nothing, asks nothing, and
rolls no dice: every run produces byte-for-byte the same file, so the
judged text is exactly the sentence quoted above, with no surprises hiding
in environment variables or timestamps.

Run it locally with:

```bash
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
