# 🕵️ Playbook: Competitor analysis

**Goal:** know what your competitors post, what actually performs for them, and which ads they're paying to promote.

[⬅ All playbooks](README.md) · [Catalog](../catalog/README.md)

---

## What you'll use

| Need | Actor |
|---|---|
| TikTok accounts + all their videos | [TikTok Profile Scraper](https://apify.com/clockworks/tiktok-profile-scraper) |
| Instagram reels per account | [Instagram Reel Scraper](https://apify.com/apify/instagram-reel-scraper) |
| Instagram feed posts | [Instagram Post Scraper](https://apify.com/apify/instagram-post-scraper) |
| Who they're working with | [Instagram Mentions Scraper](https://apify.com/apify/instagram-tagged-scraper) |
| Their TikTok ads | [TikTok Ads Scraper](https://apify.com/lexis-solutions/tiktok-ads-scraper) |
| Their Facebook + Instagram ads | [Meta Ads Library Scraper](https://apify.com/jmlp/meta-ad-library-scraper) |
| What their audience says | [TikTok Comments Scraper](https://apify.com/clockworks/tiktok-comments-scraper) / [Instagram Comments Scraper](https://apify.com/apify/instagram-comment-scraper) |
| More competitors you didn't know about | [Instagram Related Profiles Scraper](https://apify.com/afanasenko/instagram-related-profiles-scraper) |

## Step 1: Make your competitor list

Start with 5–10 accounts. To find more, run **Instagram Related Profiles Scraper** on your top 2 competitors. Instagram's "similar accounts" are often your real competition.

## Step 2: Pull their last 30–60 posts

**TikTok:**

```json
{
  "profiles": ["competitor_one", "competitor_two"],
  "profileScrapeSections": ["videos"],
  "profileSorting": "latest",
  "resultsPerPage": 50,
  "excludePinnedPosts": true
}
```

**Instagram reels:**

```json
{ "username": ["competitor_one", "competitor_two"], "resultsLimit": 50 }
```

A reel item includes fields like `caption`, `hashtags`, `mentions`, `likesCount`, `commentsCount`, `videoPlayCount`, `videoDuration`, `timestamp`, `paidPartnership` and `musicInfo`.

## Step 3: Build the comparison table

One row per competitor:

| Metric | How |
|---|---|
| Posts per week | count posts in the last 30 days ÷ 4.3 |
| Median views | median of `playCount` / `videoPlayCount` |
| Engagement rate | median of `(likes + comments + shares) / views` |
| Top format | tag the top 10 posts by format (tutorial, POV, slideshow, talking head...) |
| Average length | mean `videoMeta.duration` / `videoDuration` |
| Paid partnerships | count `paidPartnership: true` on Instagram |

Use **median**, not average. One viral hit can make an average useless.

## Step 4: Find their "greatest hits"

For each competitor, flag posts with **3× or more** their median views. Read those posts carefully: the hook, the first frame text, the topic, the CTA. Patterns appear quickly.

## Step 5: Check their ads

- **TikTok:** run TikTok Ads Scraper with `{"advertiserName": "Brand Name", "country": "US"}` (or `query` for a keyword).
- **Meta:** run Meta Ads Library Scraper with the brand's Facebook `pageID` or a `keyword`.

Ads that have been running for **weeks** are usually the ones making money. Note their angle and offer.

## Step 6: Mine the comments

Run a comments scraper on each competitor's top 5 posts. Look for:

- **Questions** they didn't answer → content ideas for you
- **Complaints** → your positioning
- **Requests** ("do one about...") → free topic research

## Step 7: Repeat monthly

Schedule the profile runs monthly and keep the history. Changes in cadence, format or ad spend are often the earliest signal of a competitor's new strategy.
