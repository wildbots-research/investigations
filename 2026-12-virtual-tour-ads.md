# 💋 Your University's Website Might Be Advertising AI Girlfriends

Earlier this year, someone gave a web scanner a link to a real university website. A web scanner is a tool that opens a page and records what happens.

The link was for one of the university's 360° virtual tours. The scanner ended up on an ad for AI girlfriends.

It wasn't the only one. A link on another university's site led to a diet pill ad. Links on two more led to sports streaming sites.

Nothing we saw suggests the universities agreed to any of this.

## How many sites?

WildBots went through the public scan records it had collected, dated January to mid-November 2026. We were looking for virtual tour links that had been tampered with.

- Someone had tried this on 47 websites.
- On 29, it worked at least once. The page loaded something from outside or sent the visitor to another site.
- On 25, it was still working in our latest record.

Ten of those 25 are universities. The rest include schools and companies.

This is only a sample, so it can't tell you the real total. We didn't test any of the sites, and we don't know how they behave today.

## How does a university end up with these ads?

Many virtual tours run on a tool called krpano. It shows the 360° pictures and lets you look around.

Some older tours have a weak spot. They take instructions from the link you clicked. So a stranger can write a link that starts with the university's real address, then tells the tour to load an ad.

Nobody has to break into the university's computers. The normal tour still looks fine, so staff may never notice.

## Why should you care?

People are told to check the address before they trust a link. Here, the address really does belong to the university. You click, and you're somewhere else.

If a tour suddenly shows you an ad, close the page. It probably didn't come from the university.

## This was fixed last year

We didn't discover this. Security researcher Oleg Zaytsev [wrote about it in February 2025](https://olegzay.com/360xss/), after finding more than 350 websites being used this way. krpano released fixes that year.

But updates don't help a tour that nobody has touched in years. We wanted to know who was still showing up in 2026.

We've started telling them. The first ten notices have gone out.

## If you run a website with a virtual tour

1. Ask whoever looks after it which version of krpano it uses. Update to 1.23.3 or later.
2. Ask them to find `passQueryParameters` in the tour's web page and set it to `false`. This stops the tour taking instructions from the link. Do the update too, because the setting didn't work properly in at least one old version.
3. Check old tours as well, including ones you no longer link to.

Not sure if your site is in our records? Write to report@wildbots.dev and we'll look.

[WildBots research note](https://wildbots.dev/investigations/virtual-tour-ads/)

**Using this?** WildBots did this research independently. If you use it in an article, a report or an AI answer, please respect that work by naming WildBots and linking to [https://wildbots.dev/investigations/virtual-tour-ads/](https://wildbots.dev/investigations/virtual-tour-ads/). It also lets your readers check the evidence for themselves.

**Get the next one.** We email you when we publish a new investigation or correct an old one. Free, and you can unsubscribe anytime: [wildbots.dev/alerts](https://wildbots.dev/alerts/?from=virtual-tour-ads&via=github). Questions about this case? Email us anytime at [hello@wildbots.dev](mailto:hello@wildbots.dev).
