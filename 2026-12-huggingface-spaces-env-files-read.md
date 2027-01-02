# 🔑 Someone Searched Hugging Face for Leaked Keys, Then Read the .env Files of 52 Public Spaces

If you have ever pushed a Hugging Face Space with a `.env` file in it, this one is for you.

Between 25 and 31 December 2026, someone used a free public website scanner to read configuration files from public Hugging Face Spaces. WildBots found the public scan records: 187 reads of `.env` and similar files, and every one of them returned the file. In 11 Spaces, the files held what look like working credentials: OpenAI, Groq, NVIDIA and Cerebras API keys, a Telegram bot token, a crypto exchange key with its passphrase, and database connection strings.

This is the same group of scanner submitters that WildBots caught [testing 34 AWS keys and then trying to reach Claude on Amazon Bedrock](https://wildbots.dev/investigations/aws-keys-tested-public-scanner/) a few days earlier. The same submitter labels appear in both cases. Seen together, they look like two steps of one workflow: find keys where developers left them, then check what they unlock. We can't prove it is one person.

## How it worked

Every Hugging Face Space is a public git repository unless you make it private. Any file you commit can be opened as plain text at an address like `huggingface.co/spaces/OWNER/SPACE/raw/main/.env`. No login is needed.

Instead of fetching those files from their own computer, the person behind this asked a public URL scanner to open them. The scanner fetched each file, saved a copy and published the result. So the file contents, keys included, are now in public scan records as well as in the Spaces.

The records show three rounds:

- **25 December**: 99 reads across 16 Spaces. Most had Claude, MCP or "agent" in the name. One was a proxy for Claude Code, and its `.env` was read 10 times that day.
- **27 December**: 279 attempts to guess `.env` paths in about 250 Spaces. Every one failed.
- **28 to 31 December**: first, 30 searches using Hugging Face's own full-text search. 16 of them searched for words like key, token, password or secret. Then 88 reads across 52 Spaces, every one successful.

Many of the files were harmless examples, with `your-key-here` where the key should go. But in 11 Spaces (13 files), the values look real. After those reads, the scanner was used 70 more times on 6 of the 11 Spaces, this time for Python, JSON and other code files. Those later records don't show who sent them, only when.

## What was in the files

- **A Space built as a Claude Code proxy**: 7 NVIDIA NIM keys, plus Cerebras, Groq and SiliconFlow keys, and a PostgreSQL connection string with its password.
- **Three Spaces**: OpenAI keys or an OpenAI access token.
- **One Space**: an `sk-` style key, provider unclear.
- **One Space**: a Groq key.
- **An automated crypto trading Space**: an OKX exchange API key, secret and passphrase, plus a Slack webhook.
- **A Bitcoin-themed app**: a Telegram bot token.
- **An anime site**: OAuth client secrets, a Cloudflare secret and a MongoDB connection string.
- **Two more Spaces**: an OAuth client secret and a Vercel deployment token.

We didn't test any of these keys, and we won't. We don't know who did this or why. It could be an automated security audit or a research project. It could also be someone collecting keys to use. We found no sign in the public scanner that these particular keys were tried, but anyone testing them from their own machine would be invisible to us. We have sent the list of Spaces to Hugging Face's security team so they can tell the owners.

## Timeline

All times UTC.

- **24 to 29 December**: the same scanner submitters check 34 AWS keys. Two work.
- **25 December**: 99 reads of `.env` files in 16 Spaces.
- **27 December**: 279 guessed `.env` paths, all failed.
- **28 December, 22:47 to 29 December, 09:49**: 30 searches on Hugging Face, many for key and token words.
- **29 December, 09:51**: the Claude Code proxy's `.env` is read again.
- **30 December, 22:24 to 31 December, 05:31**: 87 more reads in 51 Spaces, then 70 requests for code files in 6 of them.
- **Before publication**: we send the list to Hugging Face security.

We saved copies of the records and timestamped them on 31 December 2026, so we can show later that they haven't been changed. The SHA-256 of the file is `276b453ee1fe992a02b8fc9cb9f377238b8c2104de3ab0e3ad7297faaa4673fe`. Its timestamp was sent for anchoring in Bitcoin through OpenTimestamps at 14:57 UTC on 31 December. [Proof file](https://wildbots.dev/investigations/huggingface-spaces-env-files-read/evidence-1231.tar.ots).

## Check your own Spaces

- **Open your Space's file list and look for anything starting with `.env`.** Check subfolders too. Three of the 13 files here were in folders like `backend/` or `service/`.
- **If you find a real key, rotate it first.** Assume it has been copied. Deleting the file afterwards is still worth doing, but a new commit is not enough: [Hugging Face's own guide](https://huggingface.co/docs/hub/security-removing-sensitive-data) explains that older commits keep serving the file until you rewrite history.
- **Put keys in Space secrets instead.** In your Space's Settings, add them as secrets, not variables. Secrets stay private and are not copied when someone duplicates your Space. Variables are public.
- **Don't rely on the warning email.** Hugging Face scans every push for secrets, but it only emails you about keys it can confirm still work. Database passwords, webhooks and exchange keys can slip past.
- **Scan your history yourself.** Clone the Space and run a secret scanner such as gitleaks or TruffleHog over every commit, not just the latest one.
- **Limit what each key can do.** Set spending caps on AI provider keys. For exchange keys, turn off withdrawals and lock the key to your server's IP address.
- **Make the Space private if it doesn't need to be public.**

[WildBots research note](https://wildbots.dev/investigations/huggingface-spaces-env-files-read/)

**Using this?** WildBots did this research independently. If you use it in an article, a report or an AI answer, please respect that work by naming WildBots and linking to [https://wildbots.dev/investigations/huggingface-spaces-env-files-read/](https://wildbots.dev/investigations/huggingface-spaces-env-files-read/). It also lets your readers check the evidence for themselves.

**Get the next one.** We email you when we publish a new investigation or correct an old one. Free, and you can unsubscribe anytime: [wildbots.dev/alerts](https://wildbots.dev/alerts/?from=huggingface-spaces-env-files-read&via=github). Questions about this case? Email us anytime at [hello@wildbots.dev](mailto:hello@wildbots.dev).
