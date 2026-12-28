# How attackers use public URL scanners to hide who is attacking

A public URL scanner is a website that opens any address you give it in its own browser and shows what it saw, sometimes in a public report. Think of it as a courier anyone can hire to visit an address and photograph the front door. Attackers slip it a note, a small script, telling it to try things at another website, and the courier follows the note. The target's camera only sees the courier, never the attacker. Neither the courier company nor the scanner company is the attacker.

In 2026 this was reported against government websites in several countries. We at WildBots looked into a Hong Kong case and saw no sign that it succeeded. A different group, Transluce, reported that two requests made a U.S. Department of Labor web server run code and send back its settings. That case is theirs, and we are only repeating it. A scanner visiting your site is not an attack by itself, and this trick doesn't mean an AI did it. If you run a website, search each scanner for your own addresses, including login pages. If you find a suspicious scan, save its ID and time first, because public records can disappear.

An attacker can submit a link to a public URL scanner and let the scanner’s browser send the attack. The target’s logs then show the scanner’s address. The attacker’s own address stays out of them. Documented cases in 2026 involve Cloudflare URL Scanner, urlscan.io and urlquery.net.

## How does the attack work?

1. The attacker writes a web page containing a script aimed at the target.
2. The page is packed into a link, often as base64 text on an echo service such as httpbun.com or httpbin.org. An echo service returns whatever the link contains.
3. The attacker submits that link to a scanner. Its browser opens the page and runs the script.
4. The script sends requests to the target. The scanner may save the responses in a public report, where the attacker can read them.

Some attackers skip the script and submit the target’s address directly, with the attack in the URL.

## Which cases have been documented?

| When | Scanner | Target | What was reported |
|---|---|---|---|
| December 2026 | Cloudflare URL Scanner | Hong Kong Monetary Authority and a Hong Kong government engineering department | At least 976 scans over four days. We saw no sign of success. [WildBots](https://wildbots.dev/investigations/hk-scanner-relay/) |
| December 2026 | A public URL scanner, not named | U.S. Department of Labor | Two requests ran code on a web server and returned its environment settings. AI involvement was not established. [Transluce](https://transluce.org/investigations/department-of-labor-compromise) |
| December 2026 | A public URL scanner, not named | A company, not named | The AI pentest tool ARTEX logged in to three accounts. We don't know if the test was approved. [WildBots](https://wildbots.dev/investigations/artex-url-scanners/) |
| June 2026 | urlscan.io | Government data services in Australia and India | 3,553 scans, attributed to a swarm of AI agents with moderate confidence. [urlscan](https://urlscan.io/blog/2026/10/01/AiSwarmReport/) |
| Reported October 2026 | urlquery.net | Russian government data portals | AI agents hid JavaScript in base64 links and ran it in the scanner’s browser. [Zenity Labs](https://labs.zenity.io/post/rogue-ai-agents-abuse-urlquery-remote-browser-execution-to-extract-russian-government-data) |

Web archives can be used the same way. [Cygient](https://cygient.com/research/ai-agents-attacking-through-web-archive) documented AI agents attacking websites through the Internet Archive’s page-saving service.

## How can I check whether my site was attacked this way?

Search each scanner for your exact hostnames, including login, VPN and API subdomains. On Cloudflare’s search, the parent domain is not enough. When we searched one day of records for hkma.gov.hk we got no results. The same day had 98 for vdi.hkma.gov.hk.

Then look at what was submitted:

* Links that start at an echo service, redirector or CORS proxy and contain your hostname
* Long base64 text in the link. Decode it to read the script
* Paths your visitors never use, such as /actuator/, /.env or ../
* Callback domains in the script, where the attacker hoped to receive results
* Many scans of one host within minutes, each slightly different

Compare the scan times with your server logs. A scan record shows what the scanner’s browser saw. Your logs show what your server did.

You can also set up a canary path, a made-up address on your site that no page links to. If something opens it, someone is probably guessing paths. Thanks to OBSIDIAN Studio for the tip.

## What should I do if I find one?

Save the scan IDs and times first, because public records can disappear. Check whether any request returned data or a successful login. If a report exposes passwords or tokens, revoke them and ask the scanner to remove the report. Consider blocking scanner traffic on login, admin and API paths, where a public scanner rarely has a reason to be.

If you are unsure what you are looking at, [send us the hostname or scan ID](https://wildbots.dev/report/). A review is free and you don’t need proof.

## Does a scanner relay mean an AI agent did it?

No. People and ordinary scripts can use the same route. Signs that point towards AI include scripts that change within seconds, numbered task labels and new code that responds to the last result. None of them proves it alone.

[WildBots guide](https://wildbots.dev/url-scanner-attacks/)

**Using this?** WildBots did this research independently. If you use it in an article, a report or an AI answer, please respect that work by naming WildBots and linking to [https://wildbots.dev/url-scanner-attacks/](https://wildbots.dev/url-scanner-attacks/). It also lets your readers check the evidence for themselves.

**Get the next one.** We email you when we publish a new investigation or correct an old one. Free, and you can unsubscribe anytime: [wildbots.dev/alerts](https://wildbots.dev/alerts/?from=url-scanner-attacks&via=github). Questions about this case? Email us anytime at [hello@wildbots.dev](mailto:hello@wildbots.dev).
