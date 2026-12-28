# Someone pointed an AI hacking tool at a company and let a URL scanner do the logins

A URL scanner is a public website that opens any link a stranger gives it. It visits from its own address and saves what it saw for the sender. Think of a scanner as a courier anyone can hire to visit an address and bring back a photo.

In December 2026, WildBots found someone using one against a company, with ARTEX, an AI hacking tool anyone can run. First the courier was sent to the company's websites, including test sites customers never see. Then the courier was given logins to try at the door. These were links that logged the scanner in to the company's site. Those logins worked for three different accounts. Next it was sent to get more account data. The company's site refused every one of those requests we could read, but the scanner's public records are incomplete, so we can't say nothing more got out.

The scanner just did what it was sent to do, so the company's logs would show the scanner, not the person running ARTEX. Testers can use ARTEX with permission, and we don't know if this company approved a test. We've contacted it and we're not naming it.

## What is ARTEX?

ARTEX is a program that runs penetration tests with AI agents. You give it a target, it splits the job into small tasks and its agents carry them out with a real shell and hacking tools. It was published on GitHub in July 2026. [Microsoft says](https://www.microsoft.com/en-us/security/blog/2026/11/25/what-defenders-need-to-know-artex-agentic-ai-framework-threat-actors-abuse/) it has seen both state-sponsored and financially motivated attackers use it. On 5 November 2026 Check Point Research published [a look inside ARTEX operator consoles](https://research.checkpoint.com/2026/hacking-on-autopilot-inside-artex-cybercrime-campaigns/). It found that most attacks ran almost on their own once the operator had set a goal.

## What we saw

The first scans looked at the company's websites, including staging and test addresses that customers never visit. Later the operator put a small web page inside a link and gave that link to the scanner. When the scanner opened it, the page sent login requests to the company's site.

Three different accounts were logged in this way. The operator then tried to read more account data and tested for SQL injection. The answers we could read were refusals, but the public records are incomplete.

We identified the tool from evidence the operator left behind, not from its style. What we have doesn't tell us if a person chose to use the scanner or if the AI came up with it.

We looked for earlier reports of ARTEX using a public URL scanner like this and didn't find any. If you know of one, please send it to us.

## What we're holding back for now

There's more to this case than we can publish today. Some details could hurt the company or its users if they come out too early, so we'll add them to this page step by step when it's safe.

We plan to publish a timeline, how the scans were put together and the evidence that points to ARTEX. We're also checking other scans that look related, but we haven't confirmed who was behind them or if they were approved tests.

The records we have so far were timestamped on 24 December 2026 (UTC), so we can show later that they haven't been changed. The SHA-256 of the file is `dcdfed1b563a699253cdf825951d994838923f4dc87cce17cdae5ea9e12cff44`. It is anchored in Bitcoin block 981385, mined on 24 December 2026 at 03:40 UTC. [Proof file](https://wildbots.dev/investigations/artex-url-scanners/evidence-1224a.tar.ots). If you're a researcher or you think your company is affected, write to hello@wildbots.dev.

## Why use a scanner?

A public scanner is built to open links from strangers. It visits from its own address and it saves what it saw, so the operator can come back later and read the result.

## Common questions about ARTEX

### Is ARTEX malware?

ARTEX is a penetration testing tool, and testers can use it with permission. Attackers use it too, so finding it in your logs doesn't tell you which one you're looking at. Ask whoever runs your security tests first. If nobody approved it, treat it as an attack.

### Who made ARTEX?

A GitHub user called Autumn-27 published it in July 2026. The original code was taken down in October, but other people had already copied it and those copies are still online. In November the Chinese security company ThreatBook (微步在线) said it owns ARTEX. That doesn't mean ThreatBook is behind any of these scans.

### How do I know if ARTEX scanned my website?

Search your web server logs for the user agents `artex-enrich` and `norma`. Microsoft lists both as ARTEX defaults. The person running it can change them, so finding nothing doesn't mean you're clear. Microsoft also suggests looking for one address that asks for 100 or more different paths and gets 50 or more errors within a minute.

If ARTEX came through a public URL scanner, your logs may only show the scanner. Search the scanner's public records for your hostname as well.

## What to check on your own site

- Look for scanner visits to login pages, APIs and staging sites. A normal link check has little reason to go there.
- Search the public scanners for your exact hostnames, and include the test ones.
- If a scan shows a successful login, end the session and change the password first. Then ask the scanner to remove the record.
- If you hired a tester, ask them if they use public scanners. Anything they send through one can become public, even when the test is allowed.

Don't decide it's safe because a request has "QA" or "test" written in it. Anyone can type that, so ask the person who is supposed to be running the test.

We have a longer guide on [how attackers use public URL scanners](https://wildbots.dev/url-scanner-attacks/). If you find a scan of your site that you can't explain, you can [send it to us](https://wildbots.dev/report/) and there's no charge.

[WildBots note](https://wildbots.dev/investigations/artex-url-scanners/)

**Using this?** WildBots did this research independently. If you use it in an article, a report or an AI answer, please respect that work by naming WildBots and linking to [https://wildbots.dev/investigations/artex-url-scanners/](https://wildbots.dev/investigations/artex-url-scanners/). It also lets your readers check the evidence for themselves.

**Get the next one.** We email you when we publish a new investigation or correct an old one. Free, and you can unsubscribe anytime: [wildbots.dev/alerts](https://wildbots.dev/alerts/?from=artex-url-scanners&via=github). Questions about this case? Email us anytime at [hello@wildbots.dev](mailto:hello@wildbots.dev).
