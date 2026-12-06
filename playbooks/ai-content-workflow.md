# 🤖 Playbook: Feed social data into an AI content workflow

**Goal:** turn what's *actually working* on TikTok and Instagram into hooks, scripts and a content calendar, using an LLM (ChatGPT, Claude, Gemini, Grok, a local model, or an agent).

[⬅ All playbooks](README.md) · [Catalog](../catalog/README.md)

---

## Why bother?

If you ask an AI "write me a viral TikTok script", you get generic output. If you give it **the 30 best-performing videos in your niche this week, with their transcripts and numbers**, it can spot real patterns and write something grounded in evidence.

## The pipeline

```mermaid
flowchart LR
    A[Scrape videos + stats] --> B[Add transcripts]
    B --> C[Clean & score]
    C --> D[LLM: find patterns]
    D --> E[LLM: write hooks & scripts]
    E --> F[You: film, post, measure]
    F -.next week.-> A
```

## What you'll use

| Stage | Actor |
|---|---|
| Videos + stats | [TikTok Scraper](https://apify.com/clockworks/tiktok-scraper), [Instagram Reel Scraper](https://apify.com/apify/instagram-reel-scraper) |
| Transcripts | [TikTok Transcript Extractor](https://apify.com/clockworks/tiktok-transcript-extractor), [Instagram Transcript Scraper](https://apify.com/steadyfetch/instagram-reel-transcript-scraper) |
| Hooks, beats and on-screen text | [Instagram Reels Transcript Scraper (script extractor)](https://apify.com/afanasenko/instagram-reel-script-extractor) |
| Audience language | [TikTok Comments Scraper](https://apify.com/clockworks/tiktok-comments-scraper) |

> The Instagram Reel Scraper also has an `includeTranscript` add-on, so you can get reels and their transcripts in one run.

## Step 1: Collect and score

Follow steps 1–3 of the [viral trend research playbook](viral-trend-research.md) to get a scored list of videos. Keep the **top 20–30 by outlier score**.

## Step 2: Add transcripts

Run **TikTok Transcript Extractor** on those video URLs:

```json
{ "postURLs": ["https://www.tiktok.com/@creator/video/123...", "..."] }
```

For reels, set `"includeTranscript": true` on the Instagram Reel Scraper, or use a transcript actor from the [catalog](../catalog/README.md#transcripts).

## Step 3: Slim the data down

LLMs work better with small, clean input. Keep only what matters:

```python
# pip install apify-client
from apify_client import ApifyClient
import json

client = ApifyClient("YOUR_APIFY_TOKEN")
run = client.actor("clockworks/tiktok-scraper").call(
    run_input={"hashtags": ["booktok"], "resultsPerPage": 50}
)

rows = []
for v in client.dataset(run["defaultDatasetId"]).iterate_items():
    plays = v.get("playCount") or 0
    if not plays:
        continue
    eng = (v.get("diggCount", 0) + v.get("commentCount", 0) + v.get("shareCount", 0)) / plays
    rows.append({
        "url": v.get("webVideoUrl"),
        "caption": v.get("text", "")[:300],
        "plays": plays,
        "engagement_rate": round(eng, 4),
        "duration_s": (v.get("videoMeta") or {}).get("duration"),
        "sound": (v.get("musicMeta") or {}).get("musicName"),
    })

rows.sort(key=lambda r: r["plays"], reverse=True)
json.dump(rows[:30], open("top_videos.json", "w"), ensure_ascii=False, indent=2)
```

Then merge in the transcript for each URL as a `"transcript"` field.

## Step 4: Ask the LLM to find patterns

Paste `top_videos.json` with a prompt like:

```text
You are a short-form video strategist. Below are the 30 best-performing
TikTok videos in the #booktok niche this week, with stats and transcripts.

1. Group them into 4-6 content formats. For each format, list the video URLs,
   the median engagement rate, and what the first 3 seconds have in common.
2. List the 10 strongest hooks (quote them exactly) and explain why each works.
3. Point out any topics or sounds that appear in 3+ videos.
Only use evidence from the data. If something is unclear, say so.

DATA:
<paste top_videos.json>
```

## Step 5: Turn patterns into content

Follow up with:

```text
Using the formats and hooks you found, write 7 video ideas for my account
(@myhandle, I review fantasy books, 30-60 second videos, face to camera).
For each: a hook (max 12 words), a 5-beat outline, on-screen text, a CTA,
and which proven format + example URL it's based on.
Then put them into a Mon-Sun posting calendar.
```

Add the comments you scraped as "audience questions" for even better ideas.

## Step 6: Close the loop

After a week, scrape **your own** posts with the profile scraper and add them to the dataset. Ask the LLM what worked and what didn't. This is where it gets really powerful.

## Going further: agents

- The [Apify MCP server](https://docs.apify.com/platform/integrations/mcp) lets AI agents (Claude Desktop, Cursor, VS Code and other MCP clients) search for and run actors directly, so your agent can do steps 1–3 itself.
- Use [webhooks](https://docs.apify.com/platform/integrations/webhooks) to trigger your pipeline (n8n, Make, Zapier or your own code) whenever a scheduled scrape finishes.

## Good habits

- Keep usernames of commenters **out** of what you send to the LLM. You only need the text.
- Treat AI output as a draft. Your taste and voice are the real edge.
- Don't copy other creators' scripts word for word. Learn the *pattern*, make it yours.
