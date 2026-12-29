# 🔎 Louis Vuitton: Someone Spent Six Hours Testing Attacks on Its Website Through Cloudflare's Free Scanner. A Few Got Through.

On 26 December 2026, someone spent six hours testing attacks on louisvuitton.com and the API behind its online stores. They didn't send the attacks from their own computer. They sent 267 of them through Cloudflare's free URL Scanner, so Louis Vuitton's servers saw Cloudflare knocking, not them.

WildBots monitors public scan records for this kind of activity. Our system raised an alert while the testing was still going on. We've told Louis Vuitton's parent company, LVMH.

Most of the attempts failed. A few didn't. In at least 10 scans, code the tester slipped into a web address ran on Louis Vuitton's US store pages, and in eight of those it tried to send the browser's cookies to an outside website. Some requests to the store API also came back with internal data. We saw no customer data and no customer accounts involved.

Louis Vuitton runs a public bug bounty programme, where outside researchers are invited to look for security holes, so this may well have been a researcher. We don't know who it was or whether they stayed within the rules.

## What the tester did

Each test was a web address with an attack written into it. The tester put each one behind a fresh short link or a small relay page, then asked Cloudflare's scanner to open it. The scanner's browser followed the link to Louis Vuitton and recorded everything that happened.

Between them, the 267 scans tried most of the classic web attacks: tricking a database into running extra commands, slipping code into pages, reaching files outside the website's folders, and calling account functions with fake access passes.

## What got through

**Most were stopped.** 205 of the 267 scans ended in an error or a block. Most of the database attacks were blocked, and none of the responses we saw shows one working.

**Code ran on two store pages.** On two pages of us.louisvuitton.com, code that the tester wrote into the address ran in the scanner's browser at least 10 times. In eight of those, it read the browser's cookies or the shop's visitor details and tried to send them to a free outside website. The cookies belonged to Cloudflare's scanner, not to a customer. But a customer tricked into opening the same kind of link would have had their readable cookies sent out the same way. We're not naming the two pages while the problem may still be there.

**Some internal data came back.** The scanner received a list of folders from the system Louis Vuitton uses to store its images and videos, about 3,600 file records from two folders labelled confidential (names, paths and product codes, not the files themselves), and the operating details of one closed store. It also reached an internal API help page and an error message from the customer system.

## Timeline

All times UTC, 26 December 2026 unless shown.

- **15:04**: first scan.
- **15:26 to 15:29**: 13 scans try store and account functions one by one. [One public scan record](https://radar.cloudflare.com/scan/0aa3b096-1f28-4e31-b64d-76f24be8fd49)
- **15:36**: first attempt to send a browser's cookies to an outside website.
- **15:39**: code also runs on a US login page.
- **19:08**: WildBots raises an alert on the activity.
- **20:42 to 21:05**: last round, aimed at the store data API. Database attacks blocked.
- **21:05**: last scan.
- **27 December, 21:44**: we email LVMH's security team with the scan records. As of 29 December we haven't had a reply.

We saved copies of all 267 records and timestamped them on 28 December 2026, so we can show later that they haven't been changed. The SHA-256 of the file is `0383967f72e4412c960fdab6692bdcf2568e8701451a8ce230a8eaca4e5c19d1`. It is anchored in Bitcoin block 981964, mined on 28 December 2026 at 07:41 UTC. [Proof file](https://wildbots.dev/investigations/louis-vuitton-scanner-tests/evidence-1228.tar.ots).

## What we don't know

- Who the tester was, and whether Louis Vuitton or its bug bounty platform knew about it.
- Whether the outside website received the cookies. The scanner records the request leaving, not what happened at the other end.
- Whether the two store pages have been fixed. We don't test sites ourselves.

## What to do

- **If you shop at louisvuitton.com:** be careful with links to the site that look odd, very long or full of strange symbols, especially in messages you didn't expect. Open the site by typing the address yourself. Nothing here suggests customer accounts were touched.
- **If you run a website:** a scanner relay hides the attacker, but not the attack. Look in your logs for requests from URL scanners that carry attack strings, and treat a burst of them like any other attack. A Content Security Policy that blocks unknown outside sites would have stopped the cookie requests.
- **If you work on Louis Vuitton's security team:** write to report@wildbots.dev and we'll send you every scan record.

[WildBots research note](https://wildbots.dev/investigations/louis-vuitton-scanner-tests/)

**Using this?** WildBots did this research independently. If you use it in an article, a report or an AI answer, please respect that work by naming WildBots and linking to [https://wildbots.dev/investigations/louis-vuitton-scanner-tests/](https://wildbots.dev/investigations/louis-vuitton-scanner-tests/). It also lets your readers check the evidence for themselves.

**Get the next one.** We email you when we publish a new investigation or correct an old one. Free, and you can unsubscribe anytime: [wildbots.dev/alerts](https://wildbots.dev/alerts/?from=louis-vuitton-scanner-tests&via=github). Questions about this case? Email us anytime at [hello@wildbots.dev](mailto:hello@wildbots.dev).
