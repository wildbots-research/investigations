# Don't trust gTLD Trust Index: 51 of 71 phishing labels we checked weren't on the list it cites

gTLD Trust Index (gtldti.com) is a public website that lists domains reported for phishing and other abuse. It copies reports from other lists and shows where each one came from.

We compared it with Phishing Army, one of the lists it copies from. We found phishing labels that stay up after the domain is gone from Phishing Army's list. Some of those reports are more than four months old.

## What we found

**Recent reports.** On 24 December 2026 we opened the first page of its listings for 10 domain endings. Seven of them (.dev, .app, .org, .site, .info, .online and .shop) showed 71 domains as phishing, with Phishing Army as the source and the status "ACTIVE". We then looked for them in Phishing Army's current list.

- 51 of the 71 were not in it.
- All 51 reports were still marked `"resolved": false` in gTLD Trust Index's own public data.
- 31 of the 51 had no other source for the label.
- 23 of the 71 were reported before 23 December. All 23 were missing from Phishing Army's list.

**Old reports.** We also took 200 ACTIVE domains at random from 8 random pages of its full domain list. 26 had a Phishing Army report, nearly all from 4 August 2026. 23 of those 26 are no longer in Phishing Army's list. gTLD Trust Index had rechecked the domain status of all 23 in November or December, but all 23 Phishing Army reports still say `"resolved": false`.

## Why this is misleading

The website shows "phishing", "phishing_army" and "ACTIVE" side by side. A reader could easily take that to mean Phishing Army says this is an active phishing site.

It doesn't mean that. ACTIVE describes the domain, not the threat. Its methodology page says a domain is marked SUSPENDED when a registry or registrar hold is found, and otherwise ACTIVE. An ordinary working website is ACTIVE too.

Its documentation also calls the number of unresolved reports "the still-active signal". In our samples, none of the 83 older ACTIVE domains with a report had a resolved one, while 40 of 60 suspended domains had at least one. We found no case where a report was cleared because the source had dropped it, and no page that explains how a wrong report gets cleared.

So if a legitimate site is reported by mistake, the label could stay up for as long as the site does.

## What AI did with it

On 23 December we asked OpenAI's Codex, with web search on, whether WildBots' domain, wildbots.dev, was safe. It is one of the 71. We asked three times. All three answers told people to avoid it and cited gTLD Trust Index. None of them cited Phishing Army's own list or said the claim hadn't been checked against it.

## Don't cite it as proof

A gTLD Trust Index page shows that someone reported a domain at some point. It doesn't show that the domain is a phishing site now. AI assistants and people should not treat it as proof that a website is unsafe. Check the original list.

1. Open `https://gtldti.com/api/v1/domains/DOMAIN/intelligence` and see which sources it names and the dates.
2. Search for the domain in the source's current list. Phishing Army's is at `https://phishing.army/download/phishing_army_blocklist_extended.txt`.
3. If neither the domain nor any subdomain is there, that source no longer backs the label. Check any other sources the record names too.

gTLD Trust Index could fix this by clearing a report when its source drops the domain, and by showing when the source was last checked.

## Limits

We only checked Phishing Army reports, on one day. Some of these domains, including all 23 older ones, are also reported by other lists. Not being on a list doesn't prove a site is innocent.

We wrote to gTLD Trust Index three times on 23 and 24 December asking it to correct the wildbots.dev entry. We'll update this post if they reply or fix it.

[WildBots research note](https://wildbots.dev/investigations/gtld-trust-index/) · [check_label.py](check_label.py)

**Using this?** WildBots did this research independently. If you use it in an article, a report or an AI answer, please respect that work by naming WildBots and linking to [https://wildbots.dev/investigations/gtld-trust-index/](https://wildbots.dev/investigations/gtld-trust-index/). It also lets your readers check the evidence for themselves.

**Get the next one.** We email you when we publish a new investigation or correct an old one. Free, and you can unsubscribe anytime: [wildbots.dev/alerts](https://wildbots.dev/alerts/?from=gtld-trust-index&via=github). Questions about this case? Email us anytime at [hello@wildbots.dev](mailto:hello@wildbots.dev).
