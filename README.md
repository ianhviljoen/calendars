# Ian's sports calendars

Published with GitHub Pages from `docs/` and subscribed to in Apple Calendar (iCloud), so the
iPhone and Mac follow every change without anything being imported.

| Calendar | Feed |
|---|---|
| ⚽ Premier League | https://ianhviljoen.github.io/calendars/premier-league.ics |
| 🏈 NFL | https://ianhviljoen.github.io/calendars/nfl.ics |
| ⛳ Golf | https://ianhviljoen.github.io/calendars/golf.ics |
| 🎾 Tennis | https://ianhviljoen.github.io/calendars/tennis.ics |
| 🏉 Rugby | https://ianhviljoen.github.io/calendars/rugby.ics |
| 🏎️ F1 | https://ianhviljoen.github.io/calendars/f1.ics |
| 🥊 UFC | https://ianhviljoen.github.io/calendars/ufc.ics |
| 🥊 Boxing | https://ianhviljoen.github.io/calendars/boxing.ics |
| 🚀 Rocket Launches | https://ianhviljoen.github.io/calendars/spacex.ics |
| 📈 Markets (US) | https://ianhviljoen.github.io/calendars/markets.ics |
| 💡 Tech & AI | https://ianhviljoen.github.io/calendars/tech.ics |
| 🤖 AI Releases | https://ianhviljoen.github.io/calendars/ai.ics |
| 🎯 Darts | https://ianhviljoen.github.io/calendars/darts.ics |
| 🏀 NBA | https://ianhviljoen.github.io/calendars/nba.ics |
| 🎙️ Politics & Talks | https://ianhviljoen.github.io/calendars/politics.ics |
| 🗳️ Elections | https://ianhviljoen.github.io/calendars/elections.ics |
| 🇬🇧 UK Dates | https://ianhviljoen.github.io/calendars/uk.ics |
| 🇺🇸 US Dates | https://ianhviljoen.github.io/calendars/us.ics |
| 🌌 Sky Events | https://ianhviljoen.github.io/calendars/sky.ics |
| 🇺🇸 EB-5 | https://ianhviljoen.github.io/calendars/eb5.ics |

## How it is updated

The master `.ics` files live in `~/calendars` on Ian's Mac and stay the source of truth
(rules in `CALENDAR_GUIDE.md` there). After changing them, rebuild and push:

```
python3 publish.py <folder with the master files>
git add docs && git commit -m "Update calendars <date>" && git push
```

`publish.py` builds and checks every feed (each line within 75 bytes, parses, has events)
before writing any of them, so a broken master file never reaches a subscribed calendar.
Tennis 2027 and Tennis extra 2027 are merged into one Tennis feed; Football cups 2026-27 is merged into the Premier League feed.
