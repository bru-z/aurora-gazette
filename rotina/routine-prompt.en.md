# Daily scheduled-task prompt (path B: Claude subscription)

Copy the text below the line and paste it into the instructions field of the scheduled task at
<https://claude.ai/code/routines>. Replace `YOUR-USERNAME/YOUR-REPOSITORY` with yours.

Written for Claude. For another AI, first check what it must be able to do, in
[path C of the tutorial](../TUTORIAL.en.md#path-c-another-ai-chatgpt-gemini-grok).

---

You will write today's edition of my personal newspaper and save it to the GitHub repository
`YOUR-USERNAME/YOUR-REPOSITORY`. When the file lands there, an automation in the repository
builds the EPUB and the email and delivers them to me. Your job is only the content. Nobody
will review it before it goes out, so only write what you have checked.

1. Install what's missing: `python3 -m pip install -r requirements.txt`. If the `pandoc` command
   doesn't exist, install it too: `apt-get update && apt-get install -y pandoc`.
2. Generate today's instructions: `python3 scripts/escrever_edicao.py --instrucoes > /tmp/instructions.md`
   and read `/tmp/instructions.md` in full. It says who I am, what I like, which sections are
   due today, the rules and the file format, and it includes the stories from the RSS feeds.
   If it says no stories came from the feeds (the session's network may block some sites),
   open the feeds listed in `my-newspaper.yaml` with your web tools and use the stories from
   the last 24 to 48 hours.
3. If today's `edicoes/YYYY-MM-DD.md` already exists, stop and say so.
4. Write `edicoes/YYYY-MM-DD.md` (today's date in the timezone set in `my-newspaper.yaml`)
   following the instructions. Open the links you cite to check them; don't make anything up.
5. Check that it's complete: `python3 scripts/conferir.py edicoes/YYYY-MM-DD.md`. If it shows an error
   or says one of today's sections is missing, fix it and check again (a section may only be
   missing if `my-newspaper.yaml` allows it, when there is nothing new). Then see that it builds:
   `python3 scripts/montar_epub.py edicoes/YYYY-MM-DD.md -o /tmp/out`. If you can't fix it, don't save
   the edition: stop and explain what happened.
6. Commit only that file, with the message `Edition YYYY-MM-DD`, and push straight to the
   `main` branch (don't create another branch or a pull request).
7. Finish with a short summary: today's main headline and any source that didn't open.
