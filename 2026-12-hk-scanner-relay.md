# Hiding behind Cloudflare’s free scanner, someone tried for four days to get into Hong Kong’s monetary authority

For four days in December 2026, someone tried to find a way into Hong Kong's monetary authority. They used Cloudflare's URL Scanner, a free tool that opens any web address you give it and posts a public report. Think of a courier anyone can hire to photograph a building's front door. From 16 to 19 December, the sender kept hiring that courier for two Hong Kong government systems: the Hong Kong Monetary Authority's (HKMA) remote login system and a Civil Engineering and Development Department (CEDD) system. Most of the time the courier carried the sender's note, a small script it followed to also try known software flaws. The targets would mostly have recorded Cloudflare's address, not the sender's. The attacker was the sender, not Cloudflare.

Every HKMA try ended on its normal login or logout page. Cloudflare's public records show no sign that any attempt got in at either Hong Kong system, but we can't see the targets' own records, so we can't be sure. We don't know who, or how many people, sent the notes. The visits stayed within about 07:00 to 23:00 Hong Kong time, and the evidence points to an AI coding tool on a schedule, but we can't tell how much a person controlled it.

## What we saw

Cloudflare’s public scan records show at least 772 scans that touched the remote access gateway of the Hong Kong Monetary Authority (vdi.hkma.gov.hk and vdi1.hkma.gov.hk), and at least 204 that touched a Civil Engineering and Development Department system (celims.cedd.gov.hk). Cloudflare’s search returns at most 100 scans per day, and the busier HKMA host reached that cap on all four days. The real totals are higher.

At least 340 of these scans carry the same markers. They share a numbered labelling style, and their scripts report back through a1iyun.icu, a domain that imitates Alibaba Cloud’s aliyun brand. We treat those 340 as one operator. We can’t attribute the rest.

Activity ran between about 07:00 and 23:00 Hong Kong time. Nothing arrived between midnight and 07:00 on any of the four nights. Cloudflare’s records show no further scans of these hosts after 19 December 13:22 UTC, as of 21 December.

## How the relay worked

The sender submitted a link to the scanner. The link pointed at an echo service or a redirector, such as href.li, httpbun.com, r3dir.me or postman-echo.com, which returned a small web page written by the sender. When the scanner’s browser opened that page, a script inside it sent requests to the target. The script then reported each result by looking up a hostname under a1iyun.icu, with the result written into the hostname. The sender’s own name servers answered those lookups and logged them.

Each scan carried a different script. A new version arrived every one to five minutes while the operator was active.

## What it tried

The HKMA gateway runs F5 BIG-IP Access Policy Manager. The scripts tried publicly known F5 weaknesses: reading files through the management interface, reaching the management API without logging in, and injecting commands into the logout page. On the CEDD system they tried to read server files and configuration, a known Laravel debug-page flaw, and exposed source code.

## Did it work

Not as far as the scan records show. Every HKMA attempt ended on the gateway’s standard logout or login page. Requests to the management API were redirected to that same logout page. None of the file-reading requests reached the CEDD server, because the browser blocked them before they left.

The command-injection attempts asked the gateway to look up an a1iyun.icu name. If any had run, that lookup would have gone to the sender’s name servers, which we can’t see.

## An AI working on a timer

The evidence points to an AI coding tool running on a schedule.

* It started like clockwork. On 17, 18 and 19 December the first scans arrived at 07:01:22, 07:01:21 and 07:01:24 Hong Kong time. On the first three days they stopped at about 23:00.
* The code is machine-made. We decoded 234 of the operator’s scripts. Their label numbers rose from 105 to 2,292 in three days. 58 submissions came less than 20 seconds apart, almost always with a changed script. Nobody writes code that fast by hand.
* The code reads like an AI’s. Each version reworked the one before it, and 55 were near-complete rewrites. The scripts run tidy experiments, with control requests labelled warm, selftest, ctl and base alongside the real attempts labelled expr, oob and ARMED.

A skilled attacker with a template generator could produce some of this. Somebody probably chose the targets and set the hours, but we can’t tell how much they did after that.

## Hong Kong was not the only target

Scripts with a similar style of numbered labels were also probing systems that belong to a company in mainland China. We checked 1,195 of those scans and found the same callback domain, a1iyun.icu, in eight. The scans may share a tool or a sender. We can’t tell which.

These scans also ran between midnight and 06:00 Hong Kong time on three nights, when the Hong Kong scans had stopped. The scan records show no sign that any attempt succeeded.

We are not naming the company. We reported the activity to China’s national CERT (CNCERT/CC) on 21 December.

## Update, 29 December: what happened next

We went back through every scan from 17 October to 23 December. Four new facts:

* **It was planned.** Someone opened two of the attacker's reporting addresses on a public scanner on 27 November, 19 days before the first attack on the HKMA. The reporting system was already set up.
* **It moved on within 90 minutes.** The last scan of the HKMA came at 13:22 UTC on 19 December. At 14:52 the same day, the same reporting address showed up in attacks on the mainland Chinese company. That link is now firmer than we wrote before: the address hadn't been made public yet, so it's unlikely someone else copied it.
* **There was one more target.** From 18 to 19 December, 31 scans probed a company in Hong Kong, including tests for a well-known Java logging flaw (Log4Shell) that reported back to the same address. We've told the company and are not naming it. The records show no sign that it worked.
* **Cloudflare records China as the sender's country.** Every one of the 470 HKMA and 142 CEDD scan reports we hold lists the submitter's country as China. That's the country Cloudflare saw, which a VPN can change.

The last scan with any of the attacker's markers was at 02:25 UTC on 21 December, ten hours before we sent our first reports. So our reports didn't make them stop. We have seen nothing from them since.

## Indicators

* a1iyun.icu, registered on 9 March 2026 through Alibaba Cloud. The subdomain hajimi.a1iyun.icu is delegated to ns1.a1iyun.icu and ns2.a1iyun.icu.

  Update, 24 December 2026: We reported this domain to Alibaba Cloud. They asked for more evidence, so we sent them the scan records, and they've now told us the report is valid and that they will notify the party we reported. The domain was still active when we checked on 24 December.
* oast.online callback hosts in some HKMA scans.
* Relays: href.li, httpbun.com, is.gd, htmlpreview.github.io, html-preview.github.io, r3dir.me and the postman-echo.com redirect-to endpoint.

## Timestamp proof

Our evidence bundle holds the search results and scan lists behind this note. Its SHA-256 is `1060db3888f9f807b4d0cf7edf934376d35bf507cfe6f965aaccd84e53854539`. It is anchored in Bitcoin block 981060, mined on 21 December 2026 at 12:49 UTC. [Proof file](https://wildbots.dev/investigations/hk-scanner-relay/evidence-1221a.tar.ots)

A second bundle covers the mainland China activity. Its SHA-256 is `2d92599443cb16c97c582572d7b45e446ae445e6b34a08d36345883126752122`. It is anchored in Bitcoin block 981112, mined on 21 December 2026 at 23:57 UTC. [Proof file](https://wildbots.dev/investigations/hk-scanner-relay/evidence-1221b.tar.ots)

The bundles stay private. Researchers and journalists can request them at hello@wildbots.dev.

Updated on 29 December 2026 with what happened after 19 December. On 24 December we checked more scans and corrected the section about the company in mainland China. An earlier version made the link to the Hong Kong scans sound stronger than our evidence did at the time.

[WildBots research note](https://wildbots.dev/investigations/hk-scanner-relay/)

**Using this?** WildBots did this research independently. If you use it in an article, a report or an AI answer, please respect that work by naming WildBots and linking to [https://wildbots.dev/investigations/hk-scanner-relay/](https://wildbots.dev/investigations/hk-scanner-relay/). It also lets your readers check the evidence for themselves.

**Get the next one.** We email you when we publish a new investigation or correct an old one. Free, and you can unsubscribe anytime: [wildbots.dev/alerts](https://wildbots.dev/alerts/?from=hk-scanner-relay&via=github). Questions about this case? Email us anytime at [hello@wildbots.dev](mailto:hello@wildbots.dev).
