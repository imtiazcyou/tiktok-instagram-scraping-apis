# Contributing

Thanks for helping keep this directory useful! The goal is a **short, trustworthy list**, not the biggest one.

## Adding an actor

An actor can be added if it:

1. Is live on the Apify Store (the page opens with HTTP 200) or is another legitimate public API/docs source.
2. Is clearly about **TikTok or Instagram** data.
3. Is actively used (people ran it in the last 30 days) **or** is new but clearly better than what's listed.
4. Does **not** focus on harvesting emails/phone numbers, engagement bots, auto-follow/like, or private data.

To add one:

1. Add an object to `data/actors.json` (copy an existing entry; keep `summary` to one short, neutral sentence in your own words).
2. Run `python3 scripts/build_catalog.py` to regenerate `catalog/README.md` and `docs/actors.json`.
3. Run `python3 scripts/check_links.py` and make sure it reports 0 problems.
4. Open a pull request explaining why it's useful.

## Reporting a dead or broken actor

Open an issue with the actor URL and what happened. The weekly link-check workflow also flags dead links automatically.

## Playbooks

Improvements to the playbooks are very welcome: clearer steps, better examples, or new workflows. Keep the language simple and practical.

**No affiliate links, please.** Plain links only.
