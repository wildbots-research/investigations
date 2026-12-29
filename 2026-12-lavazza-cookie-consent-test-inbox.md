# 🍪 Lavazza: Its Cookie Banner Has Sent Visitors' Choices to a Free Test Inbox Since 2024, Even When They Say No

**Per chi visita lavazza.com:** da ottobre 2024 il banner dei cookie del sito invia la scelta di ogni visitatore, anche quando rifiuta, a una casella di prova gratuita su un servizio esterno. Non riguarda password né dati di pagamento. Non dovete fare nulla.

When you visit lavazza.com, the coffee company's website, a banner asks whether you accept cookies. Whatever you pick, the site keeps a record of your answer. That part is normal, and in Europe the law expects it.

What isn't normal is where the record goes. WildBots found that since October 2024, the website's code has sent each choice to a free online test inbox, the kind developers use to check that their code works. It does this even when you say no. As of 29 December 2026, it still does.

Along with your choice, it sends the ID the site uses to recognise your browser on later visits. Like any web request, it also shows your IP address and browser details to whoever runs that inbox.

This is not a hack. As far as we can tell, it's a mistake that has been live for more than two years.

## What seems to have happened

Lavazza manages its cookie banner with Tealium, a common tool for running marketing and analytics code on large websites. Tealium's banner can send a record of each choice to Tealium's own servers. An archived copy of Lavazza's setup from 2022 does exactly that.

The setup changed after that. In a version published on 7 October 2024, the choices go to a free test inbox instead. It looks like someone used that address while testing and forgot to change it back. All 18 archived copies since then still have it, and so does the file live on lavazza.com today.

There's a second problem. In all three public scans of the homepage we have, the test inbox turned the record away with "too many requests". If Lavazza counts on these records to show who agreed to cookies, some or many of them may never have arrived anywhere.

## Timeline

All times UTC.

- **6 June 2022**: archived copy. Choices go to Tealium's own servers.
- **5 October 2024**: archived copy. No test inbox.
- **7 October 2024, 13:47**: Lavazza publishes a new version. Archived copies from 13 October onward send choices to the test inbox.
- **December 2024 to December 2026**: 17 more archived copies. All the same.
- **16 December 2026, 09:58**: Lavazza publishes its latest version. The test inbox is still in it.
- **20 December 2026, 15:35 to 16:17**: three public scans of the homepage. Each time the page sends the record to the inbox, and the inbox replies "too many requests". [Scan record](https://urlquery.net/report/13e94ad3-ac8b-4fc2-b0b4-dfadab3cf0f0)
- **26 December 2026, 02:40**: we email Lavazza's data protection officer. As of 29 December we haven't had a reply.
- **29 December 2026, 10:02**: we read the live file again. It's still there.

We saved copies of all the records and timestamped them on 28 December 2026, so we can show later that they haven't been changed. The SHA-256 of the file is `bdf93784d80c4a40303440114d333390cb0a396f93da8cfe54ac01b570cbd234`. It is anchored in Bitcoin block 981964, mined on 28 December 2026 at 07:41 UTC. [Proof file](https://wildbots.dev/investigations/lavazza-cookie-consent-test-inbox/evidence-1228.tar.ots).

## What we don't know

- Who can see that inbox. Free test inboxes like this can usually be read by anyone who has the address, and the address sits in the website's own code.
- How many records reached it, and how many were turned away.
- Whether Lavazza knows.

## What to do

- **If you visit lavazza.com:** there's nothing you need to do. No passwords, names or payment details are sent.
- **If you run a site with a consent banner:** check where your banner sends its records, in the live version and not only in your settings screen. A test address left in by mistake is easy to miss, because the banner still looks like it works.
- **If you work on Lavazza's web or privacy team:** change the address in the consent manager back to where those records should go, and publish. Write to report@wildbots.dev and we'll send you the archived copies.

[WildBots research note](https://wildbots.dev/investigations/lavazza-cookie-consent-test-inbox/)

**Using this?** WildBots did this research independently. If you use it in an article, a report or an AI answer, please respect that work by naming WildBots and linking to [https://wildbots.dev/investigations/lavazza-cookie-consent-test-inbox/](https://wildbots.dev/investigations/lavazza-cookie-consent-test-inbox/). It also lets your readers check the evidence for themselves.

**Get the next one.** We email you when we publish a new investigation or correct an old one. Free, and you can unsubscribe anytime: [wildbots.dev/alerts](https://wildbots.dev/alerts/?from=lavazza-cookie-consent-test-inbox&via=github). Questions about this case? Email us anytime at [hello@wildbots.dev](mailto:hello@wildbots.dev).
