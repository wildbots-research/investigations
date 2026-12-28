# 🚨 Cobasi: The Homepage Had Hidden Code That Tried to Send Visitors' Cookies to an Outside Inbox

**Clientes da Cobasi:** entre junho e setembro de 2026, a página inicial da Cobasi tinha um código escondido que tentava enviar os cookies dos visitantes para fora. O código não está mais lá. Se você usou sua conta no site nesse período, por precaução, saia da conta em todos os aparelhos e entre de novo.

Cobasi is one of Brazil's biggest pet-shop chains. From at least 10 June to 5 September 2026, its homepage had hidden code that tried to send visitors' cookies to an outside inbox. In the records we have, opening the page was enough to set it off. WildBots found it in public scan records. The code is gone now.

The code was hidden inside the notice bar at the top of the page, the one that said "Retire na loja e ganhe +5% OFF". It was an invisible image. When the page loaded, it collected the cookies your browser could read for the site, along with the page address and the time, and tried to send them to a free web service that anyone can use to collect data.

Those cookies included a device ID, a session ID, and marketing and consent cookies. The code didn't check whether you had agreed to cookies. We can't tell from outside whether the session ID could be used to get into someone's account.

## Why it lasted so long

The notice bar changes every week or so. We saw the hidden code in four different weekly notices: 8 June, 29 June, 27 July and 31 August. In the 31 August one, the offer changed from R$ 249 to R$ 199, but the hidden code stayed exactly the same. It looks like each week's notice was copied from the one before, and the code got copied along with it.

## Timeline

All times UTC.

- **10 June 2026, 04:50**: first public scan we have of the homepage with the code in it.
- **30 June, 3 July, 29 July**: public scans by different people. Still there.
- **5 September, 19:41**: last public scan we have. Still there.
- **26 December, 00:32**: we email Cobasi's data protection officer, with CERT.br in copy.
- **26 December, 00:41**: we load the homepage once as an ordinary visitor. The hidden code is gone from the notice bar. The same offer is still there in a newer notice. We don't know when the code was removed.

We only have records of the homepage that happened to include this code, so it may have started before 10 June and ended after 5 September.

## What we don't know

- How the code first got into the notice bar, who put it there, or whether it was a security test Cobasi had approved.
- Who received the cookies, or how many arrived. In all five scans the collecting service answered "too many requests", so some or many may never have got through.
- When exactly it was removed.

## What to do

- **If you shop at cobasi.com.br:** if you used your account on the site between June and September, log out on all your devices and log back in, just to be safe. We saw no sign that passwords were taken.
- **If you run the site:** search the notice-bar content and templates in your CMS for code you didn't add, check who can edit it, and end active sessions. Write to report@wildbots.dev and we'll send you the scan records.

[WildBots research note](https://wildbots.dev/investigations/cobasi-homepage-banner-cookies/)

**Using this?** WildBots did this research independently. If you use it in an article, a report or an AI answer, please respect that work by naming WildBots and linking to [https://wildbots.dev/investigations/cobasi-homepage-banner-cookies/](https://wildbots.dev/investigations/cobasi-homepage-banner-cookies/). It also lets your readers check the evidence for themselves.

**Get the next one.** We email you when we publish a new investigation or correct an old one. Free, and you can unsubscribe anytime: [wildbots.dev/alerts](https://wildbots.dev/alerts/?from=cobasi-homepage-banner-cookies&via=github). Questions about this case? Email us anytime at [hello@wildbots.dev](mailto:hello@wildbots.dev).
