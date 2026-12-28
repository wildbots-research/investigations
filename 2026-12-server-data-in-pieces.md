# 🚨 Someone Smuggled Data Out of Servers in Tiny Pieces. We Put Them Back Together.

Somewhere, two Windows servers have given away their names, their Windows version and the start of a settings file. Two more servers ran a command for someone and sent back the answer.

None of it left as a normal file. It was cut into small pieces and hidden inside internet names, the kind a computer looks up before it opens a website. Those names ended up in a public record, and WildBots put the pieces back together.

## Timeline

Times are UTC. They show when the pieces were recorded. The commands may have run earlier.

- **11 December 2026, 13:29 to 19:16**: pieces from two Windows Server 2022 machines. They contain the machines' names, their Windows version, and the first 206 bytes of a settings file from a backup folder named with the date 21 September 2026.
- **12 December, 13:02 to 19:08**: pieces from two servers running Liferay, software that organisations use to build websites and staff portals. Someone had run a command that asks "which user am I?" The answers are in the pieces. Their names suggest they're live systems.
- **24 December**: we find the pieces and decode them.

The settings file stops just as the connection settings begin. In this kind of file, that's usually where the database login is kept. We don't know if the rest was taken too. We found no passwords in the pieces we could read.

## What we don't know

We don't know who owns these servers, so we haven't been able to warn them. That's the main reason we're publishing this.

We also don't know if it was a break-in or a security test the owner had asked for. Some other pieces from 12 December were labelled "lab". These weren't.

We decoded the pieces in two separate AI reviews and with our own script. All three gave the same text.

## Could it be you?

We aren't publishing the server names. Check your DNS logs for early December, up to the 12th, if you run either of these:

- Windows Server 2022 with a backup folder dated 21 September 2026
- Liferay in containers

Look for lots of long, random-looking names under one outside domain. If you find them, write to report@wildbots.dev and tell us how your server names start. We'll check if they match.

[WildBots research note](https://wildbots.dev/investigations/server-data-in-pieces/)

**Using this?** WildBots did this research independently. If you use it in an article, a report or an AI answer, please respect that work by naming WildBots and linking to [https://wildbots.dev/investigations/server-data-in-pieces/](https://wildbots.dev/investigations/server-data-in-pieces/). It also lets your readers check the evidence for themselves.

**Get the next one.** We email you when we publish a new investigation or correct an old one. Free, and you can unsubscribe anytime: [wildbots.dev/alerts](https://wildbots.dev/alerts/?from=server-data-in-pieces&via=github). Questions about this case? Email us anytime at [hello@wildbots.dev](mailto:hello@wildbots.dev).
