# Daily Briefing Bot (Week 12 - Task 2)

Platform: Hermes Agent (Docker), model `upstage/solar-mini-4-5:free` via Nous Portal.
Followed the official Hermes "Daily Briefing Bot" tutorial (no e-mail or calendar sections).

## Job settings

| Setting   | Value |
|-----------|-------|
| Job name  | `morning-briefing` |
| Job ID    | `dec7f2ad04e3` |
| Schedule  | `0 8 * * 1-5` (weekdays at 08:00) |
| Timezone  | Europe/Istanbul (container started with `TZ=Europe/Istanbul`; next run shown as `08:00:00+03:00`) |
| Delivery  | `slack` (home channel `#agent` of my Slack bot from Task 1) |
| Repeat    | forever |

## Prompt (self-contained, the cron job runs in a fresh session)

```text
You are writing a morning tech briefing for Ozgur, an electrical and electronics engineering
student who follows AI agents and open-source LLMs. Search the web for news about AI agents and
open-source LLMs published in the last 24 hours; if there are fewer than 3 good stories, extend
the window to the last 72 hours. Pick the 3 most important stories and skip duplicates, press
releases and pure marketing posts. Format for Slack: first line is Morning Briefing followed by
the current date. Then for each story: a numbered bold title, a 2-sentence summary in plain
English, and the source link on its own line. End with one line: Stories: 3, window: last 24h
(or 72h if extended). Tone: concise, neutral and informative, no greeting and no closing remarks.
```

## Commands

```powershell
# create the job
docker exec hermes hermes cron create "0 8 * * 1-5" '<prompt above>' --deliver slack --name morning-briefing
# check it
docker exec hermes hermes cron list
# trigger it once manually (runs on the next gateway tick)
docker exec hermes hermes cron run dec7f2ad04e3
```

## Manual test first
Before creating the job I asked the agent in a Slack DM to search for the latest news on
"AI agents and open-source LLMs" and summarize the top 3 stories with links. Web search worked
through the Nous Portal tool gateway, so no FIRECRAWL_API_KEY was needed. I then added the
time window, skip rules and a fixed Slack format to make the prompt self-contained.