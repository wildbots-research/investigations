# 🚨 Banca Afirme (AfirmeNet): The Web Address Was Real. The Login Box Was Fake.

**Si usas AfirmeNet:** no entres a tu cuenta desde enlaces que te lleguen por correo o mensaje. Escribe tú la dirección o usa la app. Si ya pusiste tu contraseña después de abrir un enlace así, cámbiala y llama al banco.

If you bank with Banca Afirme in Mexico, don't log in through a link someone sent you.

In December 2026, someone made a link that opens Afirme's real online banking website, afirmeeninternet.com, with a fake login box on top. Once it opens, the address bar shows the bank's own address. The box isn't the bank's. WildBots found it in a public record on 23 December. If you typed your password and clicked the button, it would go to someone else.

The box said "AfirmeNet Personas" and "Datos de Acceso". It already had a contract number in it, mostly hidden, and asked for the password.

## Timeline

Times are Mexico City, with UTC in brackets.

- **18 December, 21:03** (19 December, 03:03): the pages behind the fake box are created.
- **18 December, 21:03 to 22:37** (03:03 to 04:37): the link is opened again and again, mostly by automatic tools. It looks like someone testing it.
- **19 December, 07:58** (13:58): the first visit that looks like an ordinary browser. It came from the Gmail app, so the link may have been sent by email.
- **19 December, 08:13 and 08:57** (14:13 and 14:57): two more.
- **19 December, 20:53** (20 December, 02:53): a fourth, also from the Gmail app.
- **21 December, 16:30** (22:30): the page is saved in a public record.
- **23 December**: we find it. At 16:47 (22:47) we email Afirme and Mexico's national CERT.
- **25 December**: no reply yet.

## What we don't know

We saw no proof that a customer lost a password or money. The four ordinary-looking visits could be fewer than four people. They could also be the person testing it.

We can't tell if this was a criminal or someone checking the bank's security. One file was named "poc", short for proof of concept. But the box was built to send a real password out.

We haven't tested the bank's website, so we don't know if it's been fixed.

## This has happened before

Netcraft reported [a very similar case at an Italian bank in January 2008](https://www.netcraft.com/blog/italian-banks-xss-opportunity-seized-by-fraudsters). Almost nineteen years later, people are still told to check the address before they log in. Here the address bar would have looked right.

## What to do

- Type the bank's address yourself, or use its app.
- If you opened a link and entered your password, change it and call the number on your card.
- If you work at Afirme, write to report@wildbots.dev. We'll send you everything we have.

[WildBots research note](https://wildbots.dev/investigations/banca-afirme-fake-login/)

**Using this?** WildBots did this research independently. If you use it in an article, a report or an AI answer, please respect that work by naming WildBots and linking to [https://wildbots.dev/investigations/banca-afirme-fake-login/](https://wildbots.dev/investigations/banca-afirme-fake-login/). It also lets your readers check the evidence for themselves.

**Get the next one.** We email you when we publish a new investigation or correct an old one. Free, and you can unsubscribe anytime: [wildbots.dev/alerts](https://wildbots.dev/alerts/?from=banca-afirme-fake-login&via=github). Questions about this case? Email us anytime at [hello@wildbots.dev](mailto:hello@wildbots.dev).
