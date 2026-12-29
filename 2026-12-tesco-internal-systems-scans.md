# 🔎 Tesco: Someone Mapped 47 of Its Internal Systems in Public, and Found One That Showed an Order ID Without a Login

On 28 December 2026, someone spent three hours and twenty minutes going through Tesco's internal systems one by one: payments, Clubcard, sign-in, stock, supplier orders and more. They did it with urlscan.io, a free public website scanner, so every request and every answer was published for anyone to read.

WildBots found the 334 scans the same day. Almost everything was refused. One production system wasn't. Without asking for a login, it handed over its internal statistics, and inside them were the ID of a running process and the ID of an order. About half an hour later, a scan tried to use that process ID. Tesco's system turned it away.

We saw no customer names, payment details or passwords in any of the 334 results. Tesco runs a public programme for reporting security problems, so this could have been a researcher. We don't know who it was or whether they had permission.

## What the scans tried

The scans covered 47 different Tesco web addresses, including its websites in Ireland, the Czech Republic, Slovakia and Hungary. They came from four different scanner accounts. We can't tell whether that's one person or several.

They tried the usual first steps of an attack. They looked for the maintenance pages that common web frameworks leave behind, which can reveal settings. They typed attack text into the product search to see if it would break. They tried to make Tesco's sign-out and payment pages send people on to an outside website. Some of the tests ran inside small relay pages that sent their results to an outside inbox.

## What came back

**Most of it was refused.** The sensitive maintenance pages answered "not allowed" or "not found". The payment page test was bounced back to Tesco's home page with an error. Every attempt to reach the process functions, 16 in all, was refused.

**One system talked.** A production system that Tesco uses for tax reporting on sales answered without a login. It listed 233 internal statistics and the names of its internal functions. One statistic carried a process ID and an order ID marked "in progress". The counters next to them were all zero, so we can't tell whether it was a real customer's order.

**The ID was tried.** 34 minutes after the first scan that showed the ID, a scan used it to call that system's process functions, including one that retries a process. Both calls were refused. A test version of the same system leaked two more IDs, and one of those was tried too. Also refused.

Nothing in the records shows a customer account put at risk. But internal IDs and a map of internal functions shouldn't be readable by anyone on the internet, and because the scans were public, they now are.

## Timeline

All times UTC, 28 December 2026.

- **11:40**: first scan, Tesco's Hungarian home page. [Scan record](https://urlscan.io/result/01a2bc73-be51-70cc-b650-3d7244cd19f5/)
- **11:42**: the tax-reporting system answers without a login. A second scan a minute later shows the process and order IDs.
- **12:02 to 12:15**: attack text typed into the product search.
- **12:16 to 12:17**: the leaked process ID is tried. Refused.
- **12:27 to 12:35**: 97 scans at Tesco's card checks. Half fail with server errors.
- **12:45 to 12:59**: the same kind of checks on Tesco's test systems. Another leaked ID is tried. Refused.
- **13:07 to 13:16**: tests run inside relay pages that report to an outside inbox.
- **14:12 to 15:00**: redirect tests on sign-out and payment pages. Last scan of Tesco's API at 15:00.
- **Before publication**: we email Tesco's data protection officer and ask them to pass it to their security team.

We saved copies of all 334 scan records and timestamped them on 29 December 2026, so we can show later that they haven't been changed. The SHA-256 of the file is `b772470469562c9c93116f1553dd0a154228e2cf98f18d1319c717a1e9e4a092`. It is anchored in Bitcoin block 982146, mined on 29 December 2026 at 10:37 UTC. [Proof file](https://wildbots.dev/investigations/tesco-internal-systems-scans/evidence-1229.tar.ots).

## What we don't know

- Who ran the scans, and whether Tesco knew.
- How long the tax-reporting system's statistics have been open, and whether they still are. We don't test sites ourselves.
- Whether the order ID belongs to a real customer order.

## What to do

- **If you shop at Tesco:** there's nothing you need to do. We saw no customer data.
- **If you run a website:** check that your framework's maintenance and statistics pages need a login in production, not just in your test setup. Statistics often carry labels, and labels can carry IDs.
- **If you work on Tesco's security team:** write to report@wildbots.dev and we'll send you all 334 scan records.

[WildBots research note](https://wildbots.dev/investigations/tesco-internal-systems-scans/)

**Using this?** WildBots did this research independently. If you use it in an article, a report or an AI answer, please respect that work by naming WildBots and linking to [https://wildbots.dev/investigations/tesco-internal-systems-scans/](https://wildbots.dev/investigations/tesco-internal-systems-scans/). It also lets your readers check the evidence for themselves.

**Get the next one.** We email you when we publish a new investigation or correct an old one. Free, and you can unsubscribe anytime: [wildbots.dev/alerts](https://wildbots.dev/alerts/?from=tesco-internal-systems-scans&via=github). Questions about this case? Email us anytime at [hello@wildbots.dev](mailto:hello@wildbots.dev).
