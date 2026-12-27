# Tutorial: build your own AI-made personal newspaper

*Versão em português: [TUTORIAL.md](TUTORIAL.md)*

<img src="exemplos/tutorial/tutorial-en.webp" width="100%" alt="Tutorial. From zero to your first newspaper in seven steps, no coding needed: copy it, say what you like, choose the AI, set up sending, choose where to read, run the first one and set the time. Seven windows show the sky from night until the sun is high.">

Every morning, a newspaper that is yours alone, about the topics you care about, written and
summarized by AI and delivered wherever you like: **to your Kindle**, **by email** (to read on
your phone) and/or **on a web page**. This tutorial takes you from zero to your first
newspaper, no coding required. Set aside about 40 minutes to do it calmly.

---

## Contents

1. [How it works](#1-how-it-works)
2. [What you need](#2-what-you-need)
3. [Step 1: create your copy of the newspaper](#step-1-create-your-copy-of-the-newspaper)
4. [Step 2: tell the newspaper who you are](#step-2-tell-the-newspaper-who-you-are)
5. [Step 3: choose who writes it (the AI)](#step-3-choose-who-writes-it-the-ai)
6. [Step 4: the email account that delivers it](#step-4-the-email-account-that-delivers-it)
7. [Step 5: choose where to receive it](#step-5-choose-where-to-receive-it)
8. [Step 6: your first newspaper](#step-6-your-first-newspaper)
9. [Step 7: delivery time](#step-7-delivery-time)
10. [Later: tweaks and ideas](#later-tweaks-and-ideas)
11. [When something goes wrong](#when-something-goes-wrong)

---

## 1. How it works

<img src="exemplos/how-it-works.svg" width="100%" alt="Your RSS feeds and the my-newspaper.yaml file go to Claude, which picks, checks and summarizes the news. The day's edition goes to GitHub Actions, which builds it and delivers it to the Kindle, by email and to the web site.">

Everything lives in a **GitHub repository** (a folder in the cloud with the newspaper's files).
Every day, at the time you choose:

1. The AI reads the new stories from the **RSS feeds** you picked (almost every news site has
   one) and, if you want, searches the web.
2. It picks what suits you, checks it and writes the day's edition in sections, with a main
   headline, contents and a link to every source.
3. A free GitHub automation (**GitHub Actions**) turns the edition into an EPUB booklet with a
   newspaper-style cover and contents, an email version and a web page, and delivers them.

You only touch **one file**, `my-newspaper.yaml`, which says who you are and what you like.

---

## 2. What you need

| What | For | Cost |
|---|---|---|
| A **GitHub** account ([github.com](https://github.com)) | Store the newspaper and run the automation | Free |
| A **Gmail** account (can be yours) | Send the newspaper to your Kindle and your inbox | Free |
| **Claude**, with a paid subscription or an API key ([using another AI?](#which-ai-can-i-use)) | The AI that writes | See below |
| A Kindle or the Kindle app (optional) | Read it on Kindle | — |

### Which AI can I use?

The newspaper was made for **Claude**. Check your case before you start:

| What you have | Does it work? | How it goes |
|---|---|---|
| **A paid Claude subscription** | ✅ Ready | By itself, every day ([path B](#path-b-a-scheduled-task-with-your-claude-subscription)) |
| **A Claude API key** | ✅ Ready | By itself, every day ([path A](#path-a-api-key-recommended-fully-automatic)) |
| **ChatGPT, Gemini, Grok** or another chat AI | ⚠️ With adjustments | You paste each edition by hand, or try one of its scheduled tasks ([path C](#path-c-another-ai-chatgpt-gemini-grok)) |
| **An API key** from OpenAI, Google, xAI or another company | ❌ Not yet | The program only talks to the Claude API |

Only the **writing** depends on the AI. Building the front page and delivering to your Kindle, inbox and
website works the same with any of them: the edition just has to land in the `edicoes/` folder.

> **A subscription and an API key are different things.** Paying for a chat's monthly plan doesn't usually give
> you an API key: that is created on another site and charged separately, by use.

### How much does the AI cost?

With Claude, there are two paths:

- **Path A, Claude API key** (fully automatic): you pay for what you use, with prepaid credits on
  Anthropic's platform. An edition of about 15 minutes of reading costs on average
  **roughly US$ 0.20 to 0.60 with the `claude-opus-5-6` model** (the default), or about half
  that with `claude-sonnet-5-6`. That is around US$ 6 to 18 a month with Opus. These are
  estimates: the real cost depends on the size of your newspaper, how many feeds you use and
  how many web searches the AI makes. Credits are prepaid: with auto-reload turned off, you never
  spend more than you put in.
- **Path B, a Claude subscription** (Pro, Max, Team or Enterprise): if you already subscribe,
  a Claude Code *scheduled task* writes the newspaper every day at no extra cost beyond the
  subscription (runs count toward your plan's usage limits).

GitHub and Gmail are free for this use.

---

## Step 1: create your copy of the newspaper

<img src="exemplos/tutorial/step-1.webp" width="100%" alt="The Aurora Gazette page on GitHub, with the Use this template button. In front, the Create a new repository window, with the name my-newspaper and the Private option marked as recommended.">

1. Sign in to GitHub (create an account if you don't have one).
2. Open the [template repository](https://github.com/bru-z/aurora-gazette) and click the green **Use this template > Create a new repository** button.
3. Give it a name (e.g. `my-newspaper`) and choose:
   - **Private** (recommended): your interests and editions aren't open on the internet. Only the
     services that make the newspaper (GitHub, the AI and your email) read what they need.
     Kindle and email work normally. The web site (GitHub Pages) only works on private
     repositories with a paid GitHub plan.
   - **Public**: anyone with the link can see the files and editions. Pick this if you want the
     free web site.
4. Click **Create repository**. From now on, everything happens in **your** copy.

> No "Use this template" button? Use **Fork** (top right). In a fork the automation comes turned
> off, and turning it on takes two steps: open the **Actions** tab and click **I understand my
> workflows, go ahead and enable them**; then click **Jornal do dia / Daily newspaper** on the
> left and **Enable workflow**. Without the second step, the newspaper won't run on schedule.

### Switch the newspaper to English

This template works in Portuguese and English. In your copy, **delete the file
`meu-jornal.yaml`** (the Portuguese settings): open it, click the **⋯** menu (top right of the
file) **> Delete file**, then **Commit changes**. From then on the newspaper uses
`my-newspaper.yaml` and comes out in English.

---

## Step 2: tell the newspaper who you are

<img src="exemplos/tutorial/step-2.webp" width="100%" alt="In the my-newspaper.yaml file, the name Sam, AI tools for work, easy recipes and sports are highlighted: that is what you replace. Next to it, the front page that comes out of it, The Morning Post.">

This is where the newspaper becomes **yours**. The text that comes in the file is only an example:
replace it with your own interests.

In your repository, click the **`my-newspaper.yaml`** file and then the **pencil** (✏️, "Edit
this file"). Change whatever you want and, at the end, click **Commit changes**.

The file is fully commented. To begin, three parts are enough:

### `newspaper`: name and city

```yaml
newspaper:
  name: "The Morning Post"
  motto: "News · Ideas · Culture"
  city: "Boston"
  timezone: "America/New_York"
  language: "English"
```

The name appears in large letters at the top of the front page. The timezone defines what
"today" is (e.g. `America/Chicago`, `America/Los_Angeles`, `Europe/London`).
`language` can also be "British English", "Spanish", etc.

### `reader`: who you are and what you like

This is the part that makes the biggest difference. Write as if you were telling a journalist
friend what you want to read:

```yaml
reader:
  name: "Sam"
  about: >
    Sam works in marketing, cooks on weekends and is learning to invest.
  likes:
    - AI tools for work
    - easy recipes
  avoid:
    - sports
    - celebrity gossip
```

### `sections`: the newspaper's sections

Each section has a title, an explanation of what goes in it and, if you like, the sites the news
comes from. Delete the ones that don't suit you and make your own:

```yaml
sections:
  - title: In the kitchen
    days: [sat, sun]          # optional: weekends only
    what_goes_in: >
      An easy seasonal recipe, with ingredients and short steps.
    feeds:                    # optional: where the stories come from
      - https://some-recipe-site.com/feed/
```

### What about the rest?

For your first newspaper, that is enough. But you can change much more: the **images** (the fixed
ones, which you choose, and the ones the AI looks for in each story), the **typefaces**, the tone,
the length, the quote on the front page and where to find feeds.

**👉 [PERSONALIZE.en.md](PERSONALIZE.en.md) shows it all, with examples.** It also has three
ready-made examples to copy and a request that lets an AI fill in the file for you, by chatting.

> **Mind the spaces.** YAML uses the spaces at the start of a line to know what belongs to
> what. Copy an existing section and change only the text, and it will work.

---

## Step 3: choose who writes it (the AI)

<img src="exemplos/tutorial/step-3.webp" width="100%" alt="Three paths. A: a Claude API key, by itself, daily. B: a scheduled task on your Claude plan, by itself, daily. C: another AI, such as ChatGPT, Gemini or Grok, where you paste the edition in.">

Pick **one** path. A and B are for Claude; C is for people who use another AI.

### Path A: API key (recommended: fully automatic)

1. Create an account on the platform of Anthropic, the company that makes Claude: [platform.claude.com](https://platform.claude.com).
2. Under **Billing**, add credits (US$ 5 is enough to start). Keep **auto-reload** turned **off**
   and set a monthly spending limit: even if something goes wrong, spending stops there.
3. Under **API keys**, click **Create key**, give it a name (e.g. "newspaper") and **copy the
   key** (it starts with `sk-ant-` and is shown only once).
4. In your GitHub repository: **Settings > Secrets and variables > Actions > New repository
   secret**. Name: `ANTHROPIC_API_KEY`. Value: the key. **Add secret**.

That's it: every day at the scheduled time, GitHub itself calls the AI, saves the edition and
delivers it.

> The key is like a password tied to a credit card: **never** put it in a file in the
> repository or send it in a message. Only in *Secrets*.

### Path B: a scheduled task with your Claude subscription

1. Connect GitHub to Claude at [claude.ai/code](https://claude.ai/code), if you haven't yet.
2. Open [claude.ai/code/routines](https://claude.ai/code/routines) and click **New task** (or
   **New**, then **Set up manually**, if it shows up).
3. Fill in:
   - **Name**: "My newspaper".
   - **Instructions**: copy the text from
     [`rotina/routine-prompt.en.md`](rotina/routine-prompt.en.md), replacing the repository
     name with yours.
   - **Trigger > Schedule**: daily, at the time you want the newspaper (about 20 minutes before
     you want to read it; the time here is your local time).
   - **Repository**: your newspaper repository. If you can't find this field or the next one, open
     **Advanced settings**.
   - **Cloud environment**: the default environment has limited network access and may block
     news sites. Edit the environment, keep **Network access** on **Limited** with **Allow package
     managers** checked, and list under **Allowed domains** the sites in `feeds` and `sites` of
     your `my-newspaper.yaml`, one per line (just the start of the address, like
     `feeds.bbci.co.uk`). After the first run, the list is ready to copy on GitHub, under
     **Actions**, in the "Check settings" step. Even when a site is blocked, the AI can read it
     with its own web tools, just with more effort.
   - **Model**: your choice (Opus writes better; Sonnet uses less of your limit).
4. Click **Create**. The **Run now** button, which runs it right away, is for [Step 6](#step-6-your-first-newspaper):
   first, set up the delivery in Steps 4 and 5.

> There is also a **Full** option, which opens the whole internet. It's handier but less safe: the task
> reads outside pages and can change your repository. Prefer the list of sites.

When the task saves the edition to the repository, the GitHub automation builds and delivers
it on its own. On this path you **don't** need the `ANTHROPIC_API_KEY`.

### Path C: another AI (ChatGPT, Gemini, Grok...)

> **Heads up:** this path is not ready-made. Way 1 worked in a short test with **Grok** and **Gemini**
> (December 2026), but you repeat the steps for each edition. ChatGPT and way 2 have not been tested yet.

**Way 1: by hand, with any chat that can search the web**

Do Steps 4 and 5 before you save the first edition, because saving it is what sends it.

1. Open a new chat with web search turned on and paste this request:

   ```text
   Write today's edition of my personal newspaper. Below this request there are two files:
   - my-newspaper.yaml: who I am, what I like and the sections.
     Write only today's sections (see "days").
   - FORMAT.en.md: the file format. Follow it exactly.

   Search the web for news from the last 24 to 48 hours,
   starting with each section's feeds and sites.
   Open every link before citing it. Never invent a fact, number, date
   or quote: if you couldn't confirm it, leave it out.
   Each story has 2 to 4 sentences and ends with the link to its source.
   Images: only public domain or openly licensed. Open each one's page,
   check its license, and put the author, the license and the link in the
   credit. If you couldn't confirm it, use no image.
   The front-page teasers only mention stories that are in this edition.
   Only add frase_do_dia if my-newspaper.yaml asks for a quote.

   Reply with the file content only, inside a code block,
   starting with the line ---
   ```

2. Below the request, paste the contents of your `my-newspaper.yaml` and of [`guia/FORMAT.en.md`](guia/FORMAT.en.md).
3. Read the answer and copy what is inside the code block. Check the links, and that every front-page teaser
   has a story inside: the AI sometimes gets this wrong.
4. In your repository, open the **`edicoes`** folder and click **Add file > Create new file**. The name is
   today's date as `YYYY-MM-DD.md`: for January 4, 2027, it would be `2027-01-04.md`. Paste the edition and
   click **Commit changes**.

GitHub notices the new edition, checks that it's complete, builds it and delivers it on its own.

**Way 2: automatic, if your AI has scheduled tasks**

Use the text from [`rotina/routine-prompt.en.md`](rotina/routine-prompt.en.md) in a daily task of your AI. For it
to work, the AI must be able to:

- open your GitHub repository and **save a file straight to the `main` branch**, with no pull request;
- search the web and open pages;
- run commands (Python). If it can't, give it the request from way 1;
- run at the set time. Some only run while your computer is on.

**What about another company's API key?** Not yet: the file `scripts/escrever_edicao.py` would have to
be changed.

On this path you **don't** need the `ANTHROPIC_API_KEY` either.

---

## Step 4: the email account that delivers it

<img src="exemplos/tutorial/step-4.webp" width="100%" alt="The 16-letter app password, created in the Google account with the name Newspaper, goes into the GitHub secrets, under Actions secrets: GMAIL_USER and GMAIL_APP_PASSWORD, with hidden values.">

The newspaper is delivered from a Gmail account (it can be yours). Gmail doesn't accept your
normal password for automatic sending; it uses an **app password**.

> **Not every account has app passwords.** The option may be missing on work or school accounts, with
> Advanced Protection, or when 2-Step Verification only uses security keys. If that's you, create a regular
> Gmail account just to send the newspaper: you can still receive it at any address.

1. **2-Step Verification** must be on for the Google account (Google Account > Security).
2. Open [myaccount.google.com/apppasswords](https://myaccount.google.com/apppasswords).
3. Create a password named "Newspaper" and copy the 16 characters.
4. On GitHub (**Settings > Secrets and variables > Actions**), create two secrets:

| Name | Value |
|---|---|
| `GMAIL_USER` | the Gmail address that will send |
| `GMAIL_APP_PASSWORD` | the 16-character app password |

> **Not using Gmail?** iCloud works too: create an *app-specific password* in your Apple account, use your
> email and that password in the two secrets above, and add one more, `SMTP_SERVER`, with
> `smtp.mail.me.com:587`. **Outlook and Hotmail can't be used for sending**: Microsoft no longer accepts
> passwords for this kind of email. For receiving, any address works.

---

## Step 5: choose where to receive it

<img src="exemplos/tutorial/step-5.webp" width="100%" alt="The same newspaper on a Kindle, on a phone and on a web page. Below each one, the switch that turns it on or off: kindle true, email true and site false.">

You can turn on more than one under `delivery` in `my-newspaper.yaml`. Kindle and email come turned
on: **turn off (`false`) the ones you won't use**, or the run turns red asking for the missing secret.

### On your Kindle (EPUB with cover and contents)

1. Find your device's **Send to Kindle** address: on Amazon, **Account > Content & Devices >
   Devices >** (your Kindle) **> Email**. It ends in `@kindle.com`. The **Kindle phone app**
   has one of these addresses too, so the newspaper can reach your phone with the same cover.
2. Approve the Gmail from Step 4: **Account > Content & Devices > Preferences > Personal
   Document Settings > Approved Personal Document E-mail List > Add a new approved e-mail
   address**. Without this, Amazon discards the email.
3. Create the `KINDLE_EMAIL` secret with the `@kindle.com` address.
4. In `my-newspaper.yaml`: `kindle: true`.

The newspaper shows up in your Kindle library as a document, next to your books. When it's
open, tap "Go to" to see the contents by section.

### By email (to read on your phone)

1. Create the `EMAIL_TO` secret with the address that will receive it. More than one? Separate
   them with commas: `me@gmail.com, mom@gmail.com`. Each person gets their own copy and doesn't see
   the other addresses.
2. In `my-newspaper.yaml`: `email: true`. With `epub_in_email: true`, the EPUB goes along as
   an attachment, to open in Apple Books, Google Play Books or another reader.

The newspaper arrives in the body of the email, in a single column that fits a phone screen,
with the masthead, the main headline, the contents and every section. The illustrated cover, the
section engravings and the typeface chosen for the titles are for the Kindle and the attached EPUB.

### On a web site (all editions on one page)

1. The repository must be **public** (or on a paid GitHub plan).
2. On GitHub: **Settings > Pages > Build and deployment > Source: GitHub Actions**.
3. In `my-newspaper.yaml`: `site: true`.

After the next run, the address appears under **Settings > Pages** (something like
`https://your-username.github.io/my-newspaper/`). Bookmark it on your phone or use **Add to
Home Screen** to get a newspaper icon.

---

## Step 6: your first newspaper

<img src="exemplos/tutorial/step-6.webp" width="100%" alt="The Actions tab with Daily newspaper and the Run workflow button. All five steps passed: check settings, write the edition with AI, build EPUB and email, send to Kindle and send by email. Next to it, the newspaper on the Kindle.">

**On path A:**

1. Open your repository's **Actions** tab and click **Jornal do dia / Daily newspaper** on the left.
2. Click **Run workflow** (on the right), leave the fields as they are and confirm.
3. In about 3 to 6 minutes the dot turns green ✅ if everything was written and sent, or red ❌ if
   something is missing. Click the run to see:
   - the steps (what went wrong turns red, with an explanation);
   - under **Artifacts**, the `jornal` file to download the EPUB and the HTML.
4. Check your Kindle (it can take a few minutes to arrive), your email and/or the site.

**On path B**, run the task with **Run now** at claude.ai/code/routines: when it saves the edition,
the GitHub run starts by itself. **On path C**, it starts when you save the edition in the `edicoes`
folder. **Run workflow** is only for later, to resend an edition that already exists.

> **Checking the settings only**: if `my-newspaper.yaml` has a mistake, the "Check settings"
> step turns red and tells you what to fix (for example, "section #3 has no 'title'").

> Step names in GitHub show both languages (Portuguese / English), because the same template
> serves both.

---

## Step 7: delivery time

<img src="exemplos/tutorial/step-7.webp" width="100%" alt="In the jornal.yml file, the line cron 0 11 * * *. Two clocks show that 11 AM in UTC is 6 AM in New York in winter. The sun is already high.">

**Path A:** the time is in `.github/workflows/jornal.yml`, on the `cron: "0 9 * * *"` line. It
is in **UTC**:

| I want it at | US Eastern (EST, winter) | US Pacific (PST, winter) | London (GMT, winter) |
|---|---|---|---|
| 6 AM | `cron: "0 11 * * *"` | `cron: "0 14 * * *"` | `cron: "0 6 * * *"` |
| 7 AM | `cron: "0 12 * * *"` | `cron: "0 15 * * *"` | `cron: "0 7 * * *"` |

UTC doesn't change for daylight saving time, so in summer the newspaper arrives one hour later
on the local clock (or move the cron one hour earlier in summer). GitHub sometimes starts a few
minutes late (more on busy days). If you want to read at 6 AM sharp, schedule it for 5 AM.

**Path B:** the time is the scheduled task's, in your local time.

**Path C:** the newspaper goes out when the edition is saved in the `edicoes` folder.

---

## Later: tweaks and ideas

- **Changing the newspaper**: edit `my-newspaper.yaml` anytime. The next edition already comes
  out different. Tip: after a week, reread the editions and refine each section's
  `what_goes_in` ("fewer phone launch stories", "more vegetarian recipes").
- **Redoing today's edition**: if it already exists, the AI doesn't write another one. Delete the day's file in
  the `edicoes` folder (open the file, **⋯ > Delete file**) and run it again, as in Step 6.
- **Asking the AI to change it for you**: open your repository in
  [Claude Code](https://claude.ai/code) and ask in plain English ("add a chess section on
  Sundays", "make the email font bigger").
- **Spending less** (path A): switch the model to `claude-sonnet-5-6`, lower `max_searches` or
  turn `web_search` off.
- **Colors and spacing**: for the email and site they're in `estilo/web.css`; for the Kindle,
  in `estilo/jornal.css`.

**Want to change more?** Images, typefaces, new sections and ready-made examples are in
[PERSONALIZE.en.md](PERSONALIZE.en.md).

---

## When something goes wrong

| What happened | What to do |
|---|---|
| The "Check settings" step turned red | Read the message: it names the line or section with the problem. It's almost always an extra/missing space or a colon without quotes. |
| The newspaper came out in Portuguese | Delete `meu-jornal.yaml` (see Step 1). While it exists, it wins. |
| "No ANTHROPIC_API_KEY secret" | Path A: create the secret (Step 3). Paths B and C: that's normal, ignore it. |
| "There is no edition for..." | You asked for a date that hasn't been written yet, and nothing was sent. Write that edition first, or fill in the date of an existing one under **Run workflow**. |
| "the text seems cut off at the end", "there are no stories" | The edition arrived incomplete and was not sent. Path C: copy the AI's reply again, all the way to the end. Paths A and B: run it again. |
| "The edition got too long" | Lower `reading_time` or the number of sections in `my-newspaper.yaml`. |
| "is not a Claude model" | The `model` field only takes Claude models. To use another AI, follow path C (Step 3). |
| "missing YAML header" (path C) | The edition must start with the `---` line. Delete anything the AI wrote before it, such as ` ``` ` or "Here it is", and any ` ``` ` left at the end. |
| API credit/billing error | Add credits on Anthropic's platform. |
| "The email server refused the login" | `GMAIL_APP_PASSWORD` must be the 16-letter app password, not your normal password. Also check 2-Step Verification. |
| Green run, but nothing on the Kindle | Check that the Gmail is on Amazon's approved e-mail list (Step 5) and that `KINDLE_EMAIL` is right. Delivery can take up to about 10 minutes. |
| "missing secret KINDLE_EMAIL / EMAIL_TO" | The run turns red and that delivery doesn't go out. Create the secret or turn that delivery off in `my-newspaper.yaml`. |
| I can't find "app passwords" on Google | Some accounts don't have them (see Step 4). Create a regular Gmail account just for sending. |
| A feed didn't open or "took too long" | It shows as a yellow warning; the newspaper still comes out. Check the address or swap the feed. |
| The newspaper didn't come out one day | Look at the Actions tab. To send an edition again: **Run workflow** with its date (`YYYY-MM-DD`). |
| I changed the settings, ran it again and got the same newspaper | Today's edition already existed. Delete its file in the `edicoes` folder and run it again. |
| It repeated yesterday's topic | The AI reads the last 7 days' headlines; make the rule clearer in `what_goes_in`. |
| The site doesn't show up | Settings > Pages > Source must be **GitHub Actions**, and the repository public. |
| It stopped running after a long time | GitHub pauses schedules in repositories with no activity for 60 days. Since the newspaper saves an edition every day, this rarely happens; if it does, the Actions tab shows a button to re-enable it. |

---

## What's in each folder

Folder and code names are in Portuguese (the project started in Brazil), but you only need
`my-newspaper.yaml`.

| File or folder | What it is |
|---|---|
| `my-newspaper.yaml` | **Your settings** (the only file you need to change) |
| `PERSONALIZE.en.md` | Everything you can change, with examples |
| `edicoes/` | All editions, one per day (`YYYY-MM-DD.md`) |
| `exemplos/` | Sample editions and, in `modelos/`, three ready-made settings files |
| `prompts/rules.en.md` | The general rules the AI follows (sources, images, format) |
| `rotina/routine-prompt.en.md` | The scheduled task text (paths B and C) |
| `guia/FORMAT.en.md` | The format of an edition, for anyone who wants to write one by hand |
| `scripts/` | The programs: read feeds, write with the AI, check, build the EPUB and email, send |
| `estilo/` | The look (Kindle and email/site) |
| `ilustracoes/` | The newspaper's fixed images: four sample engravings and the ones you upload |
| `fontes/` | The newspaper's typefaces, all openly licensed |
| `.github/workflows/jornal.yml` | The daily GitHub automation |

## Credits

Old Standard, UnifrakturMaguntia and Pinyon Script fonts, under the SIL Open Font License (see
`fontes/`).

Created by [Bru Z.](https://github.com/bru-z), for noncommercial use (see [`LICENSE`](LICENSE)).
