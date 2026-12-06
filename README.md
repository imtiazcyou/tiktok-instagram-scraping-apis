<div align="center">

<img src="./assets/banner.png" alt="TikTok & Instagram Scraping APIs: a curated directory for viral content research, by Md Imtiaz" width="100%" />

# TikTok & Instagram Scraping APIs

### A hand-checked directory of scrapers for viral content research

**123 live Apify actors** for TikTok videos, Instagram reels, hashtags, profiles, comments, trends and follower data,
grouped by the job you need done, plus step-by-step playbooks for using them.

[![Actors](https://img.shields.io/badge/actors-123_verified-fe2c55?style=for-the-badge)](catalog/README.md)
[![Playbooks](https://img.shields.io/badge/playbooks-4-25f4ee?style=for-the-badge)](playbooks/)
[![Links checked](https://img.shields.io/badge/links_checked-Dec_2026-00c878?style=for-the-badge)](scripts/check_links.py)
[![License: MIT](https://img.shields.io/badge/license-MIT-8b5cf6?style=for-the-badge)](LICENSE)

**[🗂️ Browse the catalog](catalog/README.md)** · **[🔎 Search it on the website](https://imtiazcyou.github.io/tiktok-instagram-scraping-apis/)** · **[📚 Read the playbooks](playbooks/)**

</div>

---

## 👋 What is this?

Finding the right scraper is harder than it should be. The Apify Store alone lists hundreds of TikTok and Instagram tools, and many of them are duplicates, abandoned or poorly reviewed.

This repo is a **short list you can trust**:

- ✅ **Every link was opened and returned HTTP 200** on 6 December 2026 (re-check anytime with `python3 scripts/check_links.py`).
- 📊 **Picked by real usage:** each actor is active (people ran it in the last 30 days) and well reviewed, or brand new but clearly focused.
- 🧭 **Organized by use case**, not by vendor, so you can go from "I want to..." to the right tool in one click.
- 📚 **Practical playbooks** that show the whole workflow, from scraping to spreadsheet to AI prompt.

> **Who is it for?** Content creators, social media managers, marketers, agencies, indie hackers and data folks who want to understand what's working on short-form video.

## 🎯 Start with what you want to do

| I want to... | Go here | Good first actor |
|---|---|---|
| 🔥 Find what's going viral in my niche this week | [Viral trend research](playbooks/viral-trend-research.md) | [TikTok Trends](https://apify.com/data_xplorer/tiktok-trends) |
| 🕵️ See what competitors post and which ads they run | [Competitor analysis](playbooks/competitor-analysis.md) | [TikTok Profile Scraper](https://apify.com/clockworks/tiktok-profile-scraper) |
| ✅ Check a creator's real reach before a sponsorship | [Creator vetting](playbooks/creator-vetting.md) | [Instagram Profile Scraper](https://apify.com/apify/instagram-profile-scraper) |
| 🤖 Feed social data into ChatGPT, Claude or an agent | [AI content workflow](playbooks/ai-content-workflow.md) | [TikTok Transcript Extractor](https://apify.com/clockworks/tiktok-transcript-extractor) |
| 🎬 Bulk-export TikTok videos with stats | [Catalog → TikTok videos](catalog/README.md#tiktok-videos) | [TikTok Scraper](https://apify.com/clockworks/tiktok-scraper) |
| 📸 Pull Instagram reels and posts | [Catalog → Instagram reels](catalog/README.md#ig-reels) | [Instagram Reel Scraper](https://apify.com/apify/instagram-reel-scraper) |
| 💬 Read what audiences say in comments | [Catalog → Comments](catalog/README.md#comments) | [TikTok Comments Scraper](https://apify.com/clockworks/tiktok-comments-scraper) |

## 🗂️ What's in the catalog

| Section | Actors | Highlights |
|---|---:|---|
| 🎬 [TikTok videos & search](catalog/README.md#tiktok-videos) | 17 | Hashtag, keyword, profile and URL video exports |
| 📸 [Instagram reels & posts](catalog/README.md#ig-reels) | 19 | Reels, posts, carousels, keyword and Boolean search |
| #️⃣ [Hashtags](catalog/README.md#hashtags) | 11 | Hashtag sizing, top vs. recent posts |
| 👤 [Profiles & creators](catalog/README.md#profiles) | 16 | Bios, follower counts, creator search |
| 💬 [Comments](catalog/README.md#comments) | 11 | Comments and reply threads on both platforms |
| 📈 [Trends, sounds & ads](catalog/README.md#trends) | 16 | TikTok Creative Center, trending audio, Meta Ad Library |
| 👥 [Followers & audience](catalog/README.md#followers) | 11 | Follower counts, lists, mentions, lookalike accounts |
| 📝 [Transcripts (AI-ready)](catalog/README.md#transcripts) | 9 | Video-to-text for LLM workflows |
| ⭕ [Instagram stories & highlights](catalog/README.md#stories) | 5 | Active stories and saved highlights |
| 🛍️ [TikTok Shop & commerce](catalog/README.md#shop) | 8 | Best-sellers, reviews, videos that sell |
| **Total** | **123** | |

## ⭐ Featured picks

The most-used, best-reviewed starting points. If you only try five, try these:

| Actor | Platform | Why it's featured |
|---|---|---|
| [TikTok Scraper](https://apify.com/clockworks/tiktok-scraper) | TikTok | The go-to all-rounder: hashtags, search, profiles and URLs in one actor, with optional transcripts. |
| [Instagram Scraper](https://apify.com/apify/instagram-scraper) | Instagram | Apify's own Instagram workhorse for posts, reels, profiles, hashtags and comments. |
| [TikTok Trends](https://apify.com/data_xplorer/tiktok-trends) | TikTok | Trending hashtags and top videos straight from TikTok Creative Center, by country. |
| [Instagram Reel Scraper](https://apify.com/apify/instagram-reel-scraper) | Instagram | Plays, likes, music and (optionally) transcripts for every reel on a profile. |
| [TikTok Comments Scraper](https://apify.com/clockworks/tiktok-comments-scraper) | TikTok | The fastest way to learn what viewers actually ask for. |

See **[best picks by goal →](catalog/README.md#-best-picks-by-goal)** for trend research, competitor analysis, creator vetting and AI workflows.

## 📚 Playbooks

| Playbook | You'll learn to |
|---|---|
| 🔥 [Viral trend research](playbooks/viral-trend-research.md) | Build a weekly "what's rising" sheet and score videos by outlier performance |
| 🕵️ [Competitor analysis](playbooks/competitor-analysis.md) | Track rival accounts, their best formats and the ads they're paying for |
| ✅ [Creator vetting](playbooks/creator-vetting.md) | Check engagement, consistency and audience quality before you pay a creator |
| 🤖 [AI content workflow](playbooks/ai-content-workflow.md) | Turn scraped posts and transcripts into hooks, scripts and a content calendar with an LLM |

## ⚡ 60-second quick start

1. Create a free [Apify account](https://apify.com/pricing) (there is a monthly free credit) and copy your API token from **Settings → API & Integrations**.
2. Pick an actor from the [catalog](catalog/README.md) and press **Try for free**, or call it from code:

```bash
# Top 20 TikTok videos for #booktok, as JSON
curl -X POST "https://api.apify.com/v2/acts/clockworks~tiktok-scraper/run-sync-get-dataset-items" \
  -H "Authorization: Bearer $APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"hashtags": ["booktok"], "resultsPerPage": 20}'
```

```python
# pip install apify-client
from apify_client import ApifyClient

client = ApifyClient("YOUR_APIFY_TOKEN")
run = client.actor("apify/instagram-reel-scraper").call(
    run_input={"username": ["natgeo"], "resultsLimit": 10}
)
for reel in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(reel["url"], reel.get("videoPlayCount"), reel.get("likesCount"))
```

API reference: [Run actor synchronously and get dataset items](https://docs.apify.com/api/v2/actor-run-sync-get-dataset-items-post) · [Python client](https://docs.apify.com/api/client/python/) · [JavaScript client](https://docs.apify.com/api/client/js/) · [Apify MCP server for AI agents](https://docs.apify.com/platform/integrations/mcp)

## ⚖️ Use responsibly

These are **third-party tools that collect publicly available data**. They are not made or endorsed by TikTok, Instagram or Meta, and not by me either. Please:

- Respect each platform's Terms of Service and the laws where you live (GDPR, CCPA and similar). Personal data is still personal data even when it's public.
- Use the data for **research and analysis**: trends, formats, aggregate performance. Don't use it to spam, harass, or build profiles of private individuals.
- For production apps that need guaranteed, compliant access, **prefer the official APIs** where you qualify: [TikTok Research API](https://developers.tiktok.com/products/research-api/), [Instagram Platform (Meta)](https://developers.facebook.com/docs/instagram-platform), and [TikTok Creative Center](https://ads.tiktok.com/business/creativecenter/) for trend browsing.
- I deliberately left out contact/email-harvesting and engagement-bot tools.

## 🔄 How this list is maintained

- Actor data lives in [`data/actors.json`](data/actors.json) and section setup in [`data/sections.json`](data/sections.json).
- `python3 scripts/build_catalog.py` regenerates [`catalog/README.md`](catalog/README.md) and the website data.
- `python3 scripts/check_links.py` re-checks every link, and a [weekly GitHub Action](.github/workflows/link-check.yml) does it automatically.
- Usage and rating numbers are a snapshot from the public Apify Store on 6 Dec 2026 and will drift over time.

## 🤝 Contributing

Know a great TikTok or Instagram actor that's missing, or spotted a dead one? Read [CONTRIBUTING.md](CONTRIBUTING.md) and open a PR or issue. Quality beats quantity here.

## 📢 Disclosure

**No affiliate links.** Every Apify link in this repo is a plain link. I don't earn anything when you sign up or run an actor.

## 📄 License

[MIT](LICENSE) © 2026 Md Imtiaz

<div align="center">

Made by **[Md Imtiaz](https://github.com/imtiazcyou)** · If this saved you time, a ⭐ helps others find it.

</div>
