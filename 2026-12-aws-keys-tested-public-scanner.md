# 🔑 Someone Used a Public Website Scanner to Test 34 AWS Keys, Then Tried to Reach Claude on Bedrock

If you use AWS access keys in code, scripts or CI, this one is for you.

Between 24 and 29 December 2026, someone used a free public website scanner to check whether AWS access keys still worked. WildBots found the 45 public scan records. They checked 34 different access keys. Most were dead. Two keys, in two different AWS accounts, still worked. Minutes after one of them worked, the same key was used to ask Amazon Bedrock for its list of Anthropic models, the family that includes Claude.

That attempt failed. So did another one, blocked by the account's own permission rules. We saw no model listed or used. But this is what the first steps of "LLMjacking" look like: find a working cloud key, check what it can reach, then run expensive AI models on someone else's bill.

## How it worked

AWS has a request called GetCallerIdentity. You send it with a key, and AWS answers with the account and user the key belongs to, or says the key is invalid. It's the standard first check for "does this key still work?"

Instead of sending those requests from their own computer, the person behind this asked a public URL scanner to open specially built AWS links. The scanner's browser made the requests, and the scanner published the results. So the answers from AWS, including account numbers and user names, are now public. Anyone can read them.

Several different scanner submitters sent the checks, sometimes within the same 15 seconds. Some of the keys looked like the example keys from AWS's own documentation, or simple test patterns. That looks like a tool checking a list of keys, more than an owner testing their own.

## What the records show

- **34 keys checked**, mostly rejected as invalid.
- **2 keys accepted** at the time, in two different AWS accounts.
- **About 14 minutes** after one key was accepted, it was used to request Bedrock's model list, filtered to Anthropic. The request failed.
- **One more key** in the second account was refused by a permission boundary. The full refusal message, with the account's policy name in it, is now public.

We don't know who did this, where the keys came from, or whether anyone had permission. We have sent the details to AWS so it can tell the two account owners.

## Timeline

All times UTC.

- **24 December 2026**: the first key checks through the public scanner.
- **25 December**: 20 scans in one day, several sent within seconds of each other.
- **28 December, 22:08**: a key in the first account is accepted. At 22:22 the same key is used to ask Bedrock for Anthropic models. It fails.
- **29 December**: a key in the second account is accepted three times. Later another key in that account is refused Bedrock access by a permission boundary.
- **Before publication**: we report both accounts to AWS.

We saved copies of the records and timestamped them on 30 December 2026, so we can show later that they haven't been changed. The SHA-256 of the file is `4d307478f25f539e08cd9cb78b4dc4a3dc7c8d81b5aa2bc3e5159fc71ef7c40e`. Its timestamp was sent for anchoring in Bitcoin through OpenTimestamps at 14:53 UTC on 30 December. [Proof file](https://wildbots.dev/investigations/aws-keys-tested-public-scanner/evidence-1230.tar.ots).

## What to do if you use AWS

- **Assume a leaked key gets tested within hours.** If a key has ever been in a public repo, a client-side app, a paste site or a support ticket, deactivate it and create a new one.
- **Look for GetCallerIdentity calls you didn't make.** In CloudTrail, a burst of these from unfamiliar places is often the first sign someone has your key.
- **Close the door to Bedrock if you don't use it.** Use a service control policy or a permissions boundary to deny `bedrock:*`. In this case, that is exactly what stopped one of the attempts.
- **Prefer short-lived credentials.** IAM Identity Center, roles and OIDC for CI give tokens that expire, so a leaked one is useless much sooner.
- **Turn on billing alerts for Bedrock.** LLMjacking often shows up on the bill first.

[WildBots research note](https://wildbots.dev/investigations/aws-keys-tested-public-scanner/)

**Using this?** WildBots did this research independently. If you use it in an article, a report or an AI answer, please respect that work by naming WildBots and linking to [https://wildbots.dev/investigations/aws-keys-tested-public-scanner/](https://wildbots.dev/investigations/aws-keys-tested-public-scanner/). It also lets your readers check the evidence for themselves.

**Get the next one.** We email you when we publish a new investigation or correct an old one. Free, and you can unsubscribe anytime: [wildbots.dev/alerts](https://wildbots.dev/alerts/?from=aws-keys-tested-public-scanner&via=github). Questions about this case? Email us anytime at [hello@wildbots.dev](mailto:hello@wildbots.dev).
