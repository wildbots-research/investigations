# 🎣 Maybank Singapore: Three Fake Maybank2u Sites Went Up Weeks Before Its Cyberattack. The Phishing Lists We Checked Don't Have Them.

**If you bank with Maybank in Singapore:** only sign in at maybank2u.com.sg or in the Maybank app. Three websites dressed up as Maybank2u appeared in October and November 2026: maybank-sg[.]com, maybanku2u.mayu2u[.]com and maybank2u-secure[.]com. They are not Maybank.

On 24 December 2026, Maybank Singapore found unusual activity on Maybank2u SG, its online banking website. [News reports](https://mustsharenews.com/maybank-cyberattack/) say about 1,160 customers were affected, and 138 of them had a total of about S$227,000 transferred out without their permission. The bank restricted the website from 25 December and says it will repay affected customers. It hasn't said how the money was taken.

WildBots looked back through public scan records for the two months before the attack. We found no sign of anyone probing Maybank Singapore's own websites. What we did find were three fake Maybank2u sites, set up six to eight weeks earlier.

We don't know whether these sites had anything to do with the attack. But they were made to look like Maybank2u Singapore, and on 29 December none of the four public phishing lists and security services we checked marked them as dangerous.

## The three sites

**maybanku2u.mayu2u[.]com**, first scanned on 30 October. The page was titled "Maybank2u | Credit Cards". The link someone scanned was a short code that sent the visitor on to a tracking address, a common pattern in phishing kits. The site's security certificate was one day old, and the server was in Singapore. [Scan record](https://urlscan.io/result/01a18ae7-6eba-75df-92f6-281501ff0fa2/)

**maybank-sg[.]com**, first scanned on 13 November. The page was titled "Maybank2u Singapore". Its certificate was issued the same day, and its server was also in Singapore. An internet scanning service still saw the site online on 24 December, the day Maybank found the attack. [Scan record](https://urlscan.io/result/01a1d709-46b8-7595-a1aa-b87f47713842/)

**maybank2u-secure[.]com**, registered on 15 October and first scanned on 16 November. It was scanned by a public phishing-intelligence feed, but the lists we checked on 29 December still don't include it. [Scan record](https://urlscan.io/result/01a1e431-a8b8-7029-b156-332f30c62083/)

Putting the server in the same country as the bank and getting a fresh certificate makes a fake site look more normal to both visitors and simple filters.

## Timeline

All times UTC.

- **15 October 2026**: maybank2u-secure[.]com is registered.
- **30 October, 03:43**: first public scan of maybanku2u.mayu2u[.]com.
- **13 November, 22:31**: first public scan of maybank-sg[.]com.
- **16 November, 11:50**: first public scan of maybank2u-secure[.]com.
- **24 December**: Maybank Singapore finds unusual activity on Maybank2u SG. maybank-sg[.]com is still online.
- **25 December**: Maybank restricts its online banking website. The app, cards and ATMs keep working.
- **29 December**: we check the three sites against four public phishing lists and security services. None marks them as dangerous.
- **Before publication**: we email Maybank's cyber security team with the three sites and the scan records.

We saved copies of all the records and timestamped them on 29 December 2026, so we can show later that they haven't been changed. The SHA-256 of the file is `661eab16ab31dc6e68ba337ca14f36d2b0c537411470e89eac1ce6b1465ae9b2`. It is anchored in Bitcoin block 982146, mined on 29 December 2026 at 10:37 UTC. [Proof file](https://wildbots.dev/investigations/maybank-singapore-fake-sites/evidence-1229.tar.ots).

## What we don't know

- Whether any of these sites was used against Maybank customers, or had anything to do with the 24 December attack. Maybank hasn't said how the money was taken.
- Who set them up, and whether they are still online. We don't visit fake sites ourselves.
- Whether there are more. Public scanners only record pages that someone asks them to open.

## What to do

- **If you bank with Maybank in Singapore:** type maybank2u.com.sg yourself or use the app. Don't sign in from a link in a text message, email or ad. If you think you entered your details on another site, call Maybank straight away.
- **If you work in security at a bank:** look for sites that copy your online banking name, not only your domain name. A fake site's page title often gives it away before anything else does.
- **If you want to know when someone fakes your bank:** add it to our free [Watchlist](https://wildbots.dev/watch/) and we'll email you when we see it.
- **If you work on Maybank's security team:** write to report@wildbots.dev and we'll send you everything we have.

[WildBots research note](https://wildbots.dev/investigations/maybank-singapore-fake-sites/)

**Using this?** WildBots did this research independently. If you use it in an article, a report or an AI answer, please respect that work by naming WildBots and linking to [https://wildbots.dev/investigations/maybank-singapore-fake-sites/](https://wildbots.dev/investigations/maybank-singapore-fake-sites/). It also lets your readers check the evidence for themselves.

**Get the next one.** We email you when we publish a new investigation or correct an old one. Free, and you can unsubscribe anytime: [wildbots.dev/alerts](https://wildbots.dev/alerts/?from=maybank-singapore-fake-sites&via=github). Questions about this case? Email us anytime at [hello@wildbots.dev](mailto:hello@wildbots.dev).
