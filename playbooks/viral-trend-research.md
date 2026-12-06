# 🔥 Playbook: Viral trend research

**Goal:** every week, find the hashtags, sounds and videos that are taking off in your niche **before** everyone else jumps on them.

[⬅ All playbooks](README.md) · [Catalog](../catalog/README.md)

---

## The idea in one line

Views alone don't tell you much. A video is "viral" when it does **much better than that creator usually does**, or when a hashtag or sound is **growing fast**. So we collect two things: what's trending platform-wide, and how individual videos perform compared to normal.

## What you'll use

| Step | Actor | Why |
|---|---|---|
| 1. Platform-wide trends | [TikTok Trends](https://apify.com/data_xplorer/tiktok-trends) or [TikTok Trending Hashtags by Country](https://apify.com/rastriq/tiktok-trends-scraper) | Trending hashtags straight from TikTok Creative Center |
| 2. Niche videos | [TikTok Scraper](https://apify.com/clockworks/tiktok-scraper) / [TikTok Hashtag Scraper](https://apify.com/clockworks/tiktok-hashtag-scraper) | Videos + stats for your niche hashtags and keywords |
| 3. Instagram side | [Instagram Hashtag Scraper](https://apify.com/apify/instagram-hashtag-scraper) + [Instagram Reels Search & Viral Finder](https://apify.com/memo23/instagram-reels-search-scraper) | Reels for the same topics |
| 4. Sounds | [TikTok Sound Scraper](https://apify.com/clockworks/tiktok-sound-scraper) + [Instagram Trending Audio](https://apify.com/s_actors/instagram-trending-audio) | How many videos use a rising sound |

## Step 1: Grab platform-wide trends (5 min)

Run **TikTok Trends** with:

```json
{
  "trendType": "hashtags",
  "countryCode": "US",
  "hashtagPeriod": "7",
  "maxItems": 100
}
```

Change `countryCode` to your market. Keep the list of hashtags that clearly relate to your niche. Those are your "seed" tags.

## Step 2: Pull niche videos (10 min)

Run **TikTok Scraper** with your seed hashtags and a couple of keywords:

```json
{
  "hashtags": ["booktok", "bookrecommendations"],
  "searchQueries": ["book review"],
  "resultsPerPage": 100,
  "videoSearchDateFilter": "PAST_WEEK",
  "videoSearchSorting": "MOST_LIKED"
}
```

> `videoSearchDateFilter` and `videoSearchSorting` are optional paid add-ons on that actor and only apply to keyword search.

Each item you get back looks roughly like this (a trimmed, flattened view from the actor's public docs; in the real JSON, `videoMeta`, `musicMeta` and `authorMeta` are nested objects):

```json
{
  "text": "🤣🤣🤣 #comeramabanana",
  "diggCount": 5344,
  "shareCount": 701,
  "playCount": 55700,
  "commentCount": 24,
  "collectCount": 291,
  "videoMeta.duration": 16,
  "musicMeta.musicName": "som original",
  "createTimeISO": "2025-08-02T18:45:03.000Z",
  "webVideoUrl": "https://www.tiktok.com/@bruniela_/video/7534061113365859586",
  "authorMeta.name": "bruniela_"
}
```

## Step 3: Score each video (the important part)

Export to CSV and open it in Google Sheets. Add these columns:

| Column | Formula idea | What it tells you |
|---|---|---|
| **Engagement rate** | `(likes + comments + shares + saves) / plays` | Did people care, or just scroll past? |
| **Save rate** | `saves / plays` | "I want to come back to this" = high-value content |
| **Share rate** | `shares / plays` | The strongest viral signal |
| **Outlier score** | `plays / creator's median plays` | 5×+ means the *idea*, not the creator, did the work |
| **Age (hours)** | `now − createTime` | Fresh + high outlier = trend still rising |

To get the creator's median plays, run the [TikTok Profile Scraper](https://apify.com/clockworks/tiktok-profile-scraper) on the creators behind your top videos (`"resultsPerPage": 30`).

**Rule of thumb:** sort by outlier score, then filter to videos less than 7 days old. The top 20 rows are your trend shortlist.

## Step 4: Check sounds

For TikTok, copy the music URL of the top videos into **TikTok Sound Scraper**:

```json
{ "musics": ["https://www.tiktok.com/music/..."], "resultsPerPage": 50 }
```

If lots of recent videos use the sound and the counts keep rising week over week, it's still worth using.

## Step 5: Repeat the Instagram side

Run **Instagram Hashtag Scraper** (`{"hashtags": ["booktok"], "resultsType": "reels", "resultsLimit": 100}`) and compare. Formats that win on **both** platforms are the safest bets.

## Step 6: Automate it

- Save each run as an Apify **Task** and add a weekly [schedule](https://docs.apify.com/platform/schedules).
- Send results to Google Sheets or Slack with an [integration or webhook](https://docs.apify.com/platform/integrations/webhooks).
- Keep each week in its own tab, so you can see which tags are **growing** rather than just big.

## What to do with the shortlist

For each trend, write down: the **hook** (first 2 seconds), the **format** (talking head, slideshow, green screen, POV...), the **sound**, and **why** you think it worked. That list is your content plan for next week. Or hand it to an LLM with the [AI content workflow](ai-content-workflow.md).
