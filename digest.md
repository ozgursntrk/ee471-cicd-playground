# Daily Tech Digest (Week 12 - Task 3)

Platform: Hermes Agent (Docker), model `upstage/solar-mini-4-5:free` via Nous Portal.
Based on the "AI News Digest" blueprint from the Hermes Automation Blueprints guide
(changed from weekly to daily, with my own interests, sources and skip rules).

## Job settings

| Setting   | Value |
|-----------|-------|
| Job name  | `evening-digest` |
| Job ID    | `f5bec1d0da39` |
| Schedule  | `0 20 * * *` (every day at 20:00) |
| Timezone  | Europe/Istanbul (next run shown as `20:00:00+03:00`) |
| Delivery  | `slack` (home channel `#agent`) |
| Repeat    | forever |

## What I changed after the first run and why
After the first run I added a skip rule for security-exploit / DRM-cracking stories and a source-balance rule
(at most 3 arXiv papers, at least one item each from Hacker News, GitHub Trending and the Hugging Face blog,
real arXiv category), because the first digest started with an HDMI/HDCP cracking story I did not want and
5 of its 7 items came from arXiv with no Hugging Face item and wrong category labels.

| | Run 1 (original prompt) | Run 2 (improved prompt) |
|---|---|---|
| HDCP / DRM cracking story | included | removed |
| arXiv papers | 5 of 7 | 3 of 7 |
| HN / GitHub Trending / HF blog | 1 / 1 / 0 | 2 / 1 / 1 |
| eess.SP paper | 0 (EEG paper labelled cs.AI) | 1 (correct label) |

## Final prompt

```text
You are curating an evening tech digest for Ozgur, an electrical and electronics engineering student.
His interests: (1) AI agents and LLMs, (2) diffusion models and generative AI for images, including
medical imaging, (3) signal processing, FPGA and embedded hardware. Use only these 4 public sources and
look at items from the last 24 hours: Hacker News front page (news.ycombinator.com), GitHub Trending
(github.com/trending), arXiv new submissions in cs.AI, cs.CV and eess.SP (arxiv.org/list/<category>/new),
and the Hugging Face blog (huggingface.co/blog). Skip rules: skip duplicates (the same story from two
sources counts once), press releases, generic AI hype without technical content, and thin listicles such
as top 10 tools posts. Also skip security exploit, hacking and DRM cracking stories, even if they mention
FPGA or AI agents. Use at most 3 arXiv papers in total, try to include at least one item each from
Hacker News, GitHub Trending and the Hugging Face blog, and for arXiv items name the real arXiv category
of the paper. Select 5 to 8 items in total. Format for Slack: first line is Evening Tech Digest followed
by the current date. Group the items under these category headers, leaving out empty categories:
AI Agents and LLMs, Generative AI and Imaging, Signal Processing and Hardware. For each item write:
a bold title, the link on its own line, a one-sentence summary, a line starting with Why it matters:
that connects it to his interests, and a line starting with Source: with the source name. Keep the
whole digest under 500 words, no greeting and no closing remarks.
```

## Commands

```powershell
docker exec hermes hermes cron create "0 20 * * *" '<first prompt>' --deliver slack --name evening-digest
docker exec hermes hermes cron run f5bec1d0da39                       # run 1
docker exec hermes hermes cron edit f5bec1d0da39 --prompt '<final prompt>'
docker exec hermes hermes cron run f5bec1d0da39                       # run 2
```