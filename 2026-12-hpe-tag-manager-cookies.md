# 🚨 HPE: A Script in hpe.com's Own Tag Manager Sent Visitors' Cookies, and the Name of Their Company, to an Outside Inbox

For about five weeks this autumn, pages on hpe.com, the website of Hewlett Packard Enterprise, loaded a small script that copied visitors' cookies and browser storage and sent them to an inbox outside HPE. WildBots found it in public scan records. The script came through HPE's own Google Tag Manager account, the tool large companies use to add marketing code to their sites.

The public scans show the script on hpe.com from 3 November to 9 December 2026. In the scans we read in full, the browser sent the data out and the inbox answered. The script had no conditions, so it ran for anyone whose browser loaded it. When we checked HPE's public Tag Manager file on 26 and 29 December, the script was gone.

We don't know who added it or whether HPE approved it. It could have been an authorised test that went live by mistake, or someone using access they shouldn't have had. HPE can tell which from its Tag Manager history.

## What the script sent

The script was 381 bytes long and not disguised in any way. It read four things from the visitor's browser and put them in one web address:

- the cookies that page code is allowed to read,
- the full address of the page,
- everything the site kept in the browser's long-term storage (localStorage),
- everything it kept for the current visit (sessionStorage).

In the three public scans we read in full, that included the visitor ID cookies from HPE's Adobe analytics, cookies from HPE's bot protection service, the session ID of the site's chat widget, and the marketing campaign that brought the visitor there.

In two of the three, it also included a company profile. Like many business-to-business sites, hpe.com looks up which company owns the network a visitor is on and keeps the answer in the browser. The script sent that too: the company name and address, annual sales, number of employees and industry. So whoever held the inbox could see which companies were reading which HPE pages, and when.

Cookies marked HttpOnly, which usually include login cookies, can't be read by a script like this. We saw no passwords or payment details.

## How widely it ran

52 public scans of hpe.com pages contacted the same inbox between 3 November and 9 December. That includes the home page, the security solutions page, the privacy page and Japanese pages. 21 of those scans started from links in HPE's own marketing emails. Others started at arubanetworks.com, juniper.net and 128technology.com, HPE brands that send visitors on to hpe.com.

A scan only records what happens when someone asks a scanner to open a page. Real visitors loaded the same pages every day, and nothing in the code limited who it ran for.

## Timeline

All times UTC.

- **3 November 2026, 07:25**: earliest public scan we found of an HPE page contacting the inbox.
- **4 November, 00:56**: home page, loaded through a Tag Manager preview link. It looks like someone tried the script out before it went live. [Scan record](https://urlscan.io/result/01a1a40e-6ac0-703c-b559-60a86816e791/)
- **12 November, 04:00**: security solutions page, reached from an HPE marketing email. Tag Manager loaded normally, with no preview link, so this was the live version every visitor got. [Scan record](https://urlscan.io/result/01a1cde9-980d-70a1-850d-2c20ed209320/)
- **4 December, 18:22**: home page, live version. Still there. [Scan record](https://urlscan.io/result/01a2424b-4374-72b5-8b16-f9987b57c6e1/)
- **9 December**: the inbox stops working and answers "service unavailable". The last scan of an HPE page that contacted it is at 16:04 the same day.
- **26 December, 08:11**: we read HPE's public Tag Manager file. The script isn't in it.
- **26 December, 09:07**: we email HPE's security team with the scan records. As of 29 December we haven't had a reply.
- **29 December, 09:59**: we read the public file again. Still clean.

We saved copies of all the records and timestamped them on 28 December 2026, so we can show later that they haven't been changed. The SHA-256 of the file is `6d4b6e8de69f9b9e1fd4fe67f60372c1d00f85f83900e98575ff0e7077797970`. It is anchored in Bitcoin block 981964, mined on 28 December 2026 at 07:41 UTC. [Proof file](https://wildbots.dev/investigations/hpe-tag-manager-cookies/evidence-1228.tar.ots).

## What we don't know

- Who added the script, and whether it was an approved test.
- Who ran the inbox, and whether it kept what it received. The browser blocked the script from reading the inbox's replies, but the requests did reach it.
- How many real visitors it ran for, and exactly when it was added and removed.

## What to do

- **If you visited hpe.com in November or early December:** there's nothing urgent. If you were signed in to an HPE account, sign out and back in, just to be safe.
- **If your company does business with HPE:** your company's name may have been sent along with the pages your staff read. That tells an outsider what you were researching, but nothing about your accounts.
- **If you run a site with Google Tag Manager:** look at every Custom HTML tag in your published version, check who can publish, and turn on two-step sign-in for everyone with access. A Content Security Policy that only allows your own data endpoints would have blocked this request.
- **If you work on HPE's web or security team:** write to report@wildbots.dev and we'll send you the scan records.

[WildBots research note](https://wildbots.dev/investigations/hpe-tag-manager-cookies/)

**Using this?** WildBots did this research independently. If you use it in an article, a report or an AI answer, please respect that work by naming WildBots and linking to [https://wildbots.dev/investigations/hpe-tag-manager-cookies/](https://wildbots.dev/investigations/hpe-tag-manager-cookies/). It also lets your readers check the evidence for themselves.

**Get the next one.** We email you when we publish a new investigation or correct an old one. Free, and you can unsubscribe anytime: [wildbots.dev/alerts](https://wildbots.dev/alerts/?from=hpe-tag-manager-cookies&via=github). Questions about this case? Email us anytime at [hello@wildbots.dev](mailto:hello@wildbots.dev).
