# Someone pointed an AI hacking tool at a company and let a URL scanner do the logins

In December 2026 we found the AI pentest tool ARTEX working against a company through a public URL scanner. The scanner's browser opened the pages and sent the login requests, so the company's logs would show the scanner's address and not the person running ARTEX.

We don't know if the company had approved a test. ARTEX is open source and anyone can run it. We've contacted the company and we're not naming it here.

## What is ARTEX?

ARTEX is a program that runs penetration tests with AI agents. You give it a target, it splits the job into small tasks and its agents carry them out with a real shell and hacking tools. It was published on GitHub in July 2026. [Microsoft says](https://www.microsoft.com/en-us/security/blog/2026/11/25/what-defenders-need-to-know-artex-agentic-ai-framework-threat-actors-abuse/) it has seen both state-sponsored and financially motivated attackers use it.

## What we saw

The first scans looked at the company's websites, including staging and test addresses that customers never visit. Later the operator put a small web page inside a link and gave that link to the scanner. When the scanner opened it, the page sent login requests to the company's site.

Three different accounts were logged in this way. The operator then tried to read more account data and tested for SQL injection. The answers we could read were refusals, but the public records are incomplete.

We identified the tool from evidence the operator left behind, not from its style. What we have doesn't tell us if a person chose to use the scanner or if the AI came up with it.

We looked for earlier reports of ARTEX using a public URL scanner like this and didn't find any. If you know of one, please send it to us.

## What we're holding back for now

There's more to this case than we can publish today. Some details could hurt the company or its users if they come out too early, so we'll add them to this page step by step when it's safe.

We plan to publish a timeline, how the scans were put together and the evidence that points to ARTEX. We're also checking other scans that look related, but we haven't confirmed who was behind them or if they were approved tests.

The records we have so far were timestamped on 24 December 2026 (UTC), so we can show later that they haven't been changed. The SHA-256 of the file is `dcdfed1b563a699253cdf825951d994838923f4dc87cce17cdae5ea9e12cff44`. If you're a researcher or you think your company is affected, write to hello@wildbots.dev.

## Why use a scanner?

A public scanner is built to open links from strangers. It visits from its own address and it saves what it saw, so the operator can come back later and read the result.

## What to check on your own site

- Look for scanner visits to login pages, APIs and staging sites. A normal link check has little reason to go there.
- Search the public scanners for your exact hostnames, and include the test ones.
- If a scan shows a successful login, end the session and change the password first. Then ask the scanner to remove the record.
- If you hired a tester, ask them if they use public scanners. Anything they send through one can become public, even when the test is allowed.

Don't decide it's safe because a request has "QA" or "test" written in it. Anyone can type that, so ask the person who is supposed to be running the test.

We have a longer guide on [how attackers use public URL scanners](https://wildbots.dev/url-scanner-attacks/). If you find a scan of your site that you can't explain, you can [send it to us](https://wildbots.dev/report/) and there's no charge.

[WildBots note](https://wildbots.dev/investigations/artex-url-scanners/)
