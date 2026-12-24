# The tool said it ignored your chat log. The log is public anyway.

aider is a free, open-source AI helper for writing code. It saves your whole conversation with the AI as a file inside your project, called `.aider.chat.history.md`.

Most projects like this use git, a program that keeps every saved version of a project. GitHub is a website where people share those projects in public. A `.gitignore` is a list that tells git which files to leave out, so they never get saved into the project's versions or shared.

The first time you start aider in a project, it offers to put its own files on that list. If you say yes, it prints this, and the same lines go into the chat log:

```
Add .aider* to .gitignore (recommended)? (Y)es/(N)o [Yes]: y
Added .aider* to .gitignore
```

aider does write that line into `.gitignore`. But it only changes the copy on your own computer. It does not save that change into the project's versions, so it never reaches GitHub unless you save and upload it yourself.

We read a random sample of 200 aider chat logs that were already public on GitHub. In 72 of those 200 (36%), the log itself says aider had added the rule. In 15 of the 200 (7.5%; across all the public aider logs we could find, probably between 5% and 11%), the log contained what looked like an API key or token, a secret code that lets a program use someone's account. We did not test whether any of them worked.

The 36% only describes logs that leaked. Projects where the list did its job have no public log for us to find. So it does not tell you how often aider's protection fails. The message itself is accurate, but a user who answered yes could easily think the matter was settled.

## What the public history shows

We checked the saved versions of all 72 projects. None of the logs show aider failing to write the rule.

- In 30 projects, the rule never reached GitHub at all.
- In 21, the chat log was saved into the project first and the rule came later. Once git is already keeping a file, adding it to the list does not remove it.
- In 14, the rule was saved, later removed, and only then the log went in. Some removals came from replacing the whole list with a ready-made one, some from going back to an older version. Three were done by AI tools; in two, a user's request led to it, and in the third we cannot tell.
- In 7, the rule was in place when the log went in. Three of these were added by dragging files onto the GitHub website, which ignores the list.

A rule that exists only on your computer still works on that computer. In our test, git skipped the chat log. So in many of these projects something happened that we cannot see from outside. It could be that the log was saved before the rule existed, that the rule got lost before saving, that the files were uploaded from another copy or through the website, or that someone forced git to add the file. These are possibilities. We have no access to anyone's computer.

## Check your own project

These steps are for people who already use git. If that is not you, pass this section to whoever looks after your code. You type the commands in a terminal, the text window where you give your computer commands, inside the project folder.

1. Only looks, changes nothing. Is git keeping any aider file?
   `git ls-files | grep -i '\.aider'`
   Any output means yes, whatever the list says.

2. Only looks, changes nothing. Does the rule match, and was it ever saved into the project?
   `git check-ignore -v --no-index .aider.chat.history.md`
   then `git log --oneline -- .gitignore`.
   Keep `--no-index`. Without it, git prints nothing for files it already keeps.

3. Changes your project, so check with the project's owner first. If step 1 showed the log, tell git to stop keeping it:
   `git rm --cached --ignore-unmatch .aider.chat.history.md .aider.input.history`, then save `.gitignore` into the project and upload.
   Older versions still contain the log. Read it for keys, tokens and internal names, and change any that are real. If the project is public, either erase the old versions or assume someone has already copied the log.
