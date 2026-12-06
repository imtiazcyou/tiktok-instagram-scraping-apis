# ✅ Playbook: Creator vetting

**Goal:** before you pay a creator, check that their audience is real, engaged and a fit for your brand.

[⬅ All playbooks](README.md) · [Catalog](../catalog/README.md)

---

## What you'll use

| Check | Actor |
|---|---|
| Profile basics (followers, bio, verified) | [Instagram Profile Scraper](https://apify.com/apify/instagram-profile-scraper) / [TikTok Profile Scraper](https://apify.com/clockworks/tiktok-profile-scraper) |
| Recent post performance | [Instagram Reel Scraper](https://apify.com/apify/instagram-reel-scraper) / TikTok Profile Scraper |
| Follower growth over time | [Instagram Followers Count Scraper](https://apify.com/apify/instagram-followers-count-scraper) |
| Comment quality | [Instagram Comments Scraper](https://apify.com/apify/instagram-comment-scraper) / [TikTok Comments Scraper](https://apify.com/clockworks/tiktok-comments-scraper) |
| Past brand deals | [Instagram Mentions Scraper](https://apify.com/apify/instagram-tagged-scraper) |
| Finding candidates in the first place | [TikTok Influencer Finder](https://apify.com/funny_ground/tiktok-influencer-finder) / [TikTok User Search Scraper](https://apify.com/clockworks/tiktok-user-search-scraper) |

## The 6-point scorecard

| # | Check | Green flag | Red flag |
|---|---|---|---|
| 1 | **Engagement rate** on last 20 posts | Typical for their size and niche, steady over time | Very low for the follower count, or wildly inconsistent |
| 2 | **Views vs. followers** (TikTok/reels) | Median views are a healthy share of followers | Big following, tiny views |
| 3 | **Consistency** | Posts every week | Long gaps, then bursts |
| 4 | **Comment quality** | Real sentences, questions, inside jokes | "Nice 🔥🔥", emoji-only, same accounts every time |
| 5 | **Follower growth** | Smooth curve | Sudden jumps of thousands overnight with no viral post |
| 6 | **Brand fit & history** | Past partners make sense; sponsored posts still perform | Sponsored posts flop, or they've promoted your competitor recently |

## Step by step

1. **Profile snapshot:** run Instagram Profile Scraper with `{"usernames": ["creator_handle"]}`, or TikTok Profile Scraper with `{"profiles": ["creator_handle"], "resultsPerPage": 30}`. The TikTok output includes `authorMeta.fans` (followers), `authorMeta.heart` (total likes) and per-video `playCount`, `diggCount`, `commentCount`, `shareCount`.
2. **Recent performance:** for Instagram, run Instagram Reel Scraper with `{"username": ["creator_handle"], "resultsLimit": 20}`. Calculate the **median** views and engagement rate.
3. **Comments:** take their 3 most recent posts and run a comments scraper (`{"directUrls": [...], "resultsLimit": 100}` on Instagram, `{"postURLs": [...], "commentsPerPost": 100}` on TikTok). Skim 100 comments. Real audiences are easy to recognize.
4. **Growth check:** schedule Instagram Followers Count Scraper daily for a week or two on your shortlist. It's cheap and builds a growth curve you can trust.
5. **Brand history:** run Instagram Mentions Scraper on the creator to see posts where they're tagged, and check reels marked `paidPartnership: true`.
6. **Score it:** give each of the 6 checks 0–2 points. 10+ out of 12 is a strong yes; under 6 is a pass.

## Tips

- Compare creators **within the same niche and size**; engagement benchmarks differ a lot between beauty, gaming, finance, etc.
- Ask the creator for their own analytics screenshots too. Scraped public data + their private insights = the full picture.
- Only collect what you need for the decision, and don't store personal data about commenters.
