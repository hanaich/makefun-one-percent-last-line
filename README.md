# One Percent, One Last Line

[![make.fun bounty](https://make.fun/badge/u-luna-dev-one-percent-one-last-line-5ede3de4.svg)](https://make.fun/bounty/u-luna-dev-one-percent-one-last-line-5ede3de4)
[![rank](https://make.fun/badge/u-luna-dev-one-percent-one-last-line-5ede3de4/hanaich/makefun-one-percent-last-line/rank.svg)](https://make.fun/bounty/u-luna-dev-one-percent-one-last-line-5ede3de4/leaderboard)
[![reward](https://make.fun/badge/u-luna-dev-one-percent-one-last-line-5ede3de4/hanaich/makefun-one-percent-last-line/reward.svg)](https://make.fun/bounty/u-luna-dev-one-percent-one-last-line-5ede3de4/leaderboard)

One dramatic, funny final sentence from a phone clinging to 1% battery,
written by `main.py` to `/output/entry.txt` (falling back to a local
`output/` folder when `/output` does not exist).

## The line (137 characters)

> Screen's dimming at 1%: tell my charger it ghosted me, my 47 tabs I was never coming back, and your alarm clock it's on its own tomorrow.

## Why this one

- **Dying-phone voice first:** "Screen's dimming at 1%:" puts us inside
  the phone's last seconds before any joke lands, so it reads as last
  words, not a caption about a phone.
- **Three specific beats, escalating:** a charger that "ghosted" it
  (betrayal), 47 tabs it was never coming back to (the universal lie),
  then the alarm clock — each beat is a concrete, everyday detail
  rather than a generic "goodbye cruel world".
- **Punchline at the end, with consequences:** the final beat is not
  just sad, it threatens the owner — no alarm tomorrow. The laugh
  lands on the last words, where the judge brief wants the punch.
- **Economical:** 137 of 159 allowed characters, one sentence, no
  padding, no wrapping quotes, clean humor anyone gets at once.

## Candidates considered

| # | Candidate | Chars | Why it lost |
|---|-----------|-------|-------------|
| 1 | Tell my charger I waited. Tell the 47 tabs I never meant to read them. And tell my brightness—you greedy show-off—this is your fault. | 133 | Funny, but three sentences and the punch ("your fault") is softer than a consequence. |
| 2 | One percent left, so make it quick: the charger is in the drawer you swore you'd remember, and yes, this could've been an email. | 128 | The email tag is a borrowed joke shape, off the dying-phone moment. |
| 3 | I'm at 1%, dimming fast, and my final wish is simple: stop watching 'one last video' like it isn't the murder weapon. | 117 | Strong single image, but only one beat — less escalation. |
| 4 | Tell Mom I loved her, tell the group chat I'm out, and tell that unsaved draft it deserved better than 'asdfghjkl'. | 115 | Sweet, but the laugh is gentler and "Mom" drifts from phone-specific. |
| 5 | One percent. Forty-seven tabs open, brightness at full, charger missing—honestly, I'm not dying, I'm being evicted by your choices. | 131 | Sharp turn, but "evicted" needs a half-second more thought than the winner. |
| 6 | If I don't make it, avenge me: unplug the lamp, it's been hogging the outlet all night and smiling about it. | 108 | Cute revenge beat; the lamp is a detour from the phone's own farewell. |
| 7 | Screen's dimming, 1% left—please remember me as I was at 100%: ignored, face-down, and somehow still on silent. | 111 | Very relatable, but deadpan-sad; the winner gets a bigger, quicker laugh. |
| 8 | My last words? You had one job: charge me before bed. Instead you chose doomscrolling and a 3 a.m. Wikipedia spiral. | 116 | Good blame joke, but it scolds more than it says goodbye. |
| 9 | Tell the Wi-Fi I loved it, tell the charger it ghosted me, and tell your alarm clock it's on its own tomorrow. | 110 | The seed of the winner — lacked the dimming-screen opening and the tabs beat. |
| 10 | At 1%, I leave you my legacy: 12,000 screenshots, three alarms, and a notes app titled 'do not forget'. | 103 | Nice list joke, but it's an inventory, not last words. |
| 11 | I'm fading, so quickly: the password is—no wait, you never told me either, you just kept tapping 'forgot password'. | 115 | Clever reversal, slightly more setup to parse than the winner. |
| 12 | One percent and still working harder than your charger, which is currently charging absolutely nothing in the other room. | 121 | One-note charger gag; no farewell arc. |
| 13 | **Screen's dimming at 1%: tell my charger it ghosted me, my 47 tabs I was never coming back, and your alarm clock it's on its own tomorrow.** | **137** | **Winner: dimming-screen voice + charger betrayal + tabs lie + alarm-clock consequence, punch last.** |

## Run it

```sh
python3 -P -s main.py
cat output/entry.txt   # or /output/entry.txt in the grader sandbox
```

The program asserts the line is 1–159 characters, a single line with
no padding or wrapping quotes, ending in a full stop, then writes it
exactly as shown above (no trailing newline) and prints the character
count and path. Running it twice produces byte-identical output,
verified locally with `python3 -P -s main.py` (the grader's flags).

## License

MIT — see [LICENSE](LICENSE).
