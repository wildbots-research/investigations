# 🚨 SEMICON West: The Chip Show's Homepage Hid Code Built to Turn a Stranger Into a Site Administrator

**If you work on semiconwest.org and log in to the site:** tell your web team before you open the homepage again while logged in.

SEMICON West is the big semiconductor trade show run by SEMI, the industry association. Its website, semiconwest.org, is where exhibitors, speakers and visitors go for the event.

From October 2026, the homepage carried a piece of hidden code. WildBots found it in public scan records and archived copies of the page. For ordinary visitors it did almost nothing. It told a stranger that someone had opened the page and whether they were logged in.

The code was really written for the site's own staff. When someone logged in to the site opened the homepage, it was built to quietly use their login to do two things: create a brand-new administrator account, and give administrator rights to an account that already existed. Each time, it reported back whether that worked.

An administrator on a site like this can change any page, add their own code for every visitor, and see whatever the site keeps about its users. So if a staff member with enough rights opened the homepage while logged in, the stranger could have ended up running the website.

We don't know if that happened. Public scanners don't log in, so they only ever see the first step. It's also possible the code never fired: the way it checks whether someone is logged in depends on how this site's own design marks logged-in pages, and we can't see that from outside. Only SEMI can tell.

## How it got there

The code sat inside the homepage's own text, in the same block as a list of event highlights. It wasn't added by an advertising or analytics tool. The same edit also reformatted the list next to it, the way the site's editor does. That points to someone with an editing account on the site, not an outside visitor.

Staff kept editing the homepage after the code arrived. Between late October and mid November they added a "2026 Post Show Report" section, and the hidden code stayed where it was.

## Timeline

All times UTC.

- **17 October 2026, 23:51**: an archived copy of the homepage. The code isn't there.
- **19 October, 20:59**: another archived copy. The code is there.
- **21 October and 19 November**: archived copies. Same code.
- **13 November, 4 December and 7 December**: public scans of the homepage by different people. Same code each time, character for character. [Scan record](https://urlscan.io/result/01a1d2b8-cecd-7016-8dcb-451c1571c874/), [scan record](https://urlscan.io/result/01a25089-ee7a-775e-a8a3-c0030ba99393/)
- **26 December**: we email SEMI's US office and its offices in Taiwan, Southeast Asia and Europe. As of 29 December we haven't had a reply.
- **29 December, 10:14**: we try to read the homepage as an ordinary visitor. It now shows a browser check first, so we can't tell from outside whether the code is still there.

So the code went in some time between 17 and 19 October. It was still there on 7 December, at least seven weeks later.

We saved copies of all the records and timestamped them on 28 December 2026, so we can show later that they haven't been changed. The SHA-256 of the file is `d7cfacf41023daf333ec44a5315005a5ba0c018221a5b9ad63c579c3bf7bf812`. It is anchored in Bitcoin block 981964, mined on 28 December 2026 at 07:41 UTC. [Proof file](https://wildbots.dev/investigations/semicon-west-homepage-admin-takeover/evidence-1228.tar.ots).

## What we don't know

- Whether any staff member opened the homepage while logged in, and whether a new administrator was actually created. Only SEMI's own records can show that.
- Who put the code there, and how they got an editing account.
- Whether it's still there today.

## What to do

- **If you run a Drupal site, or any site with a web editor:** search your page content for script you didn't add. Check the list of users for administrator accounts you don't recognise, and for accounts whose rights changed recently. Limit who can put raw HTML into pages.
- **If you have an account on semiconwest.org:** you don't need to do anything unless you're staff. For ordinary visitors, the code only sent out which page they opened and whether they were logged in. The stranger would also see their IP address, as with any web request.
- **If you work on SEMI's web team:** look at the homepage content for a script you didn't add and remove it, check for new or changed administrator accounts since 17 October, log everyone out and change administrator passwords. Write to report@wildbots.dev and we'll send you the archived copies and scan records.

[WildBots research note](https://wildbots.dev/investigations/semicon-west-homepage-admin-takeover/)

**Using this?** WildBots did this research independently. If you use it in an article, a report or an AI answer, please respect that work by naming WildBots and linking to [https://wildbots.dev/investigations/semicon-west-homepage-admin-takeover/](https://wildbots.dev/investigations/semicon-west-homepage-admin-takeover/). It also lets your readers check the evidence for themselves.

**Get the next one.** We email you when we publish a new investigation or correct an old one. Free, and you can unsubscribe anytime: [wildbots.dev/alerts](https://wildbots.dev/alerts/?from=semicon-west-homepage-admin-takeover&via=github). Questions about this case? Email us anytime at [hello@wildbots.dev](mailto:hello@wildbots.dev).
