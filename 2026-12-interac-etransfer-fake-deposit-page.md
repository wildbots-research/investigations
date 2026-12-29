# 🎣 Fake Interac e-Transfer Page Is Still Online: It Offers You $1,200 and Asks You to Pick Your Bank

**Canadians:** a fake Interac e-Transfer page at interac-gateway[.]paymentrecpt[.]com says someone sent you $1,200 and asks you to pick your bank. Don't. To accept a real transfer, open your bank's app or website yourself.

**Au Canada :** une fausse page de Virement Interac, interac-gateway[.]paymentrecpt[.]com, affiche un dépôt de 1 200 $ et vous demande de choisir votre banque. N'y allez pas. Pour accepter un vrai virement, ouvrez vous-même l'application ou le site de votre banque.

WildBots found a copy of the Interac e-Transfer deposit page running on a look-alike address. Public website scanners have recorded it more than 580 times since 24 December 2026, and it was still online on 29 December at 08:01 UTC. The scanning service itself marks it as phishing with the highest score.

## What the page looks like

It has the Interac header, a "Deposit Your Money" heading, an amount of $1,200.00 CAD, a sender's name, a reference number and an expiry date. Below that is "Select Your Financial Institution" with 19 logos: ATB Financial, BMO, CIBC, Coast Capital, Desjardins, KOHO, Laurentian Bank, Manulife Bank, Meridian, National Bank, neo, PC Financial, Peoples Trust, RBC, Scotiabank, Simplii Financial, Tangerine, TD and Wealthsimple. Then a big yellow "Deposit" button.

The logos are real. The page loads them straight from Interac's own servers, which is part of why it looks right. We don't know exactly what comes after you pick a bank, because public scanners don't click. On pages like this, the next step is usually a copy of your bank's sign-in page.

[Public scan record with a screenshot](https://urlscan.io/result/01a2c0d1-2cab-7488-8105-bcbb67880b7f/)

## How to tell it's fake

- **Look at the address.** It's interac-gateway.paymentrecpt.com. That isn't Interac and it isn't your bank. Real Interac e-Transfer pages are on interac.ca.
- **Look at the date.** The page says the transfer expires on September 19, 2026. It's still up in late December.
- **You don't need a web page to accept money.** If you were really sent money, it shows up in your own bank's app or online banking, or it's deposited automatically if you use Autodeposit.
- **If you bank with Tangerine or Desjardins:** the scanning service picked out both brands on this page. A real sign-in is only ever at tangerine.ca or desjardins.com, or in their apps.

## Timeline

All times UTC.

- **19 June 2026**: paymentrecpt.com is registered.
- **17 December**: the site's security certificate starts.
- **23 December**: the earliest public scans of the page we have.
- **26 December**: we report it to Interac's phishing team. Interac's automatic reply says it will review the report.
- **29 December, 08:01**: the page is still online.
- **Before publication**: we report it again, to Interac and to the banks the scanning service named.

We saved copies of the records and timestamped them on 29 December 2026, so we can show later that they haven't been changed. The SHA-256 of the file is `f6190617b704c638224c64479beb281be264c390f251f00c3298d88a9db5a75d`. Its timestamp was sent for anchoring in Bitcoin through OpenTimestamps at about 10:58 UTC on 29 December. [Proof file](https://wildbots.dev/investigations/interac-etransfer-fake-deposit-page/evidence-1229.tar.ots).

## What we don't know

- How people are being sent to it, by text message or email.
- What the page asks for after you pick a bank.
- How many people have entered their details.

## What to do

- **If you clicked and entered your banking details:** call your bank now, using the number on the back of your card, and change your password.
- **If you got a message with this link:** don't open it. Forward it to phishing@interac.ca, and to your bank.
- **If you want to hear when someone fakes your bank:** add it to our free [Watchlist](https://wildbots.dev/watch/).

[WildBots research note](https://wildbots.dev/investigations/interac-etransfer-fake-deposit-page/)

**Using this?** WildBots did this research independently. If you use it in an article, a report or an AI answer, please respect that work by naming WildBots and linking to [https://wildbots.dev/investigations/interac-etransfer-fake-deposit-page/](https://wildbots.dev/investigations/interac-etransfer-fake-deposit-page/). It also lets your readers check the evidence for themselves.

**Get the next one.** We email you when we publish a new investigation or correct an old one. Free, and you can unsubscribe anytime: [wildbots.dev/alerts](https://wildbots.dev/alerts/?from=interac-etransfer-fake-deposit-page&via=github). Questions about this case? Email us anytime at [hello@wildbots.dev](mailto:hello@wildbots.dev).
