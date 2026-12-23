# Tutorial: build your own AI-made personal newspaper

*Versão em português: [TUTORIAL.md](TUTORIAL.md)*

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
10. [Look and illustrations](#look-and-illustrations)
11. [Later: tweaks and ideas](#later-tweaks-and-ideas)
12. [When something goes wrong](#when-something-goes-wrong)

---

## 1. How it works

```
  Your RSS feeds ────┐
  and the web        │      ┌──────────────┐      ┌───────────────┐      ┌──► Kindle (EPUB)
                     ├────► │  AI (Claude) │ ───► │ today's issue │ ───► ├──► Email on your phone
  my-newspaper.yaml ─┘      │ reads, picks │      │    (a file)   │      └──► Site with all issues
  (your interests)          │ & summarizes │      └───────────────┘
                            └──────────────┘
```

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
| **Claude** (pick one of the two paths in Step 3) | The AI that writes | See below |
| A Kindle or the Kindle app (optional) | Read it on Kindle | — |

**How much does the AI cost?** There are two paths:

- **Path A, API key** (fully automatic): you pay for what you use, with prepaid credits on
  Anthropic's platform. An edition of about 15 minutes of reading costs on average
  **roughly US$ 0.20 to 0.60 with the `claude-opus-5-6` model** (the default), or about half
  that with `claude-sonnet-5-6`. That is around US$ 6 to 18 a month with Opus. These are
  estimates: the real cost depends on the size of your newspaper, how many feeds you use and
  how many web searches the AI makes. You can set a spending limit and see each day's usage.
- **Path B, a Claude subscription** (Pro, Max, Team or Enterprise): if you already subscribe,
  a Claude Code *scheduled task* writes the newspaper every day at no extra cost beyond the
  subscription (runs count toward your plan's usage limits).

GitHub and Gmail are free for this use.

---

## Step 1: create your copy of the newspaper

1. Sign in to GitHub (create an account if you don't have one).
2. Open the template repository and click the green **Use this template > Create a new repository** button.
3. Give it a name (e.g. `my-newspaper`) and choose:
   - **Private**: only you see your interests and editions. Kindle and email work normally.
     The web site (GitHub Pages) only works on private repositories with a paid GitHub plan.
   - **Public**: anyone with the link can see the files and editions. Pick this if you want the
     free web site.
4. Click **Create repository**. From now on, everything happens in **your** copy.

> No "Use this template" button? Use **Fork** (top right). In a fork, open the **Actions** tab
> and click **I understand my workflows, go ahead and enable them**.

### Switch the newspaper to English

This template works in Portuguese and English. In your copy, **delete the file
`meu-jornal.yaml`** (the Portuguese settings): open it, click the **⋯** menu (top right of the
file) **> Delete file**, then **Commit changes**. From then on the newspaper uses
`my-newspaper.yaml` and comes out in English.

---

## Step 2: tell the newspaper who you are

In your repository, click the **`my-newspaper.yaml`** file and then the **pencil** (✏️, "Edit
this file"). Change whatever you want and, at the end, click **Commit changes**.

The file is fully commented. The main parts:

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

### `reader`: who you are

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
  heavy_news: >
    Wars and tragedies stay out; only the essentials, in a few lines.
  tone: "clear and light"
  reading_time: "15 minutes"
```

### `sections`: the newspaper's sections

Each section has a title and an explanation of what goes in it. Be specific: "3 technology
stories, always explaining what changes in practice" works better than "technology".

```yaml
sections:
  - title: In the kitchen
    days: [sat, sun]          # optional: weekends only
    what_goes_in: >
      An easy seasonal recipe, with ingredients and short steps.
    feeds:                    # optional: where the stories come from
      - https://some-recipe-site.com/feed/
```

- **`days`**: leave it out for every day. Use `mon, tue, wed, thu, fri, sat, sun`.
- **`feeds`**: RSS addresses (see below how to find them).
- **`sites`**: pages the AI may open to look things up (handy for local listings).
- **`illustration`**: optional, an image of yours at the top of the section (see
  [Look and illustrations](#look-and-illustrations)).

**Sections without feeds work too!** "Recipe of the day", "A word in another language",
"On this day in history", "A poem" or "Productivity tip" need no news: the AI writes from what
it knows and searches for (with web search on).

### How to find a site's RSS feed

- Try the site address with `/feed` or `/rss` at the end (e.g. `https://example.com/feed/`).
- Look on the site for an orange RSS icon or an "RSS" link.
- **Google News trick**: for any topic, use
  `https://news.google.com/rss/search?q=YOUR+TOPIC&hl=en-US&gl=US&ceid=US:en`
  (replace `YOUR+TOPIC` with, for example, `gardening` or `"artificial intelligence"`).
- Newsletters that only arrive by email: many have a web version with RSS (Substack ones do:
  `https://name.substack.com/feed`).

A few good feeds to start with:

| Topic | Feed |
|---|---|
| Technology | `https://www.theverge.com/rss/index.xml` |
| Technology and AI | `https://www.technologyreview.com/feed/` |
| Economy | `https://feeds.npr.org/1017/rss.xml` |
| World | `https://feeds.bbci.co.uk/news/world/rss.xml` |
| Programming | `https://stackoverflow.blog/feed/`, `https://hnrss.org/best` |

### `quote_of_the_day`, `ai`, `delivery` and `look`

- `quote_of_the_day`: for a quote in a box on the front page, remove the `#` at the start of
  the line and say what kind of quote you want (from a writer, a proverb, a verse...).
- `ai`: the model and how much it thinks (path A only). `web_search: true` lets the AI search
  beyond the feeds.
- `delivery`: turn Kindle, email and site on (`true`) or off (`false`).
- `look`: fonts and optional illustrations (see [Look and illustrations](#look-and-illustrations)).

> **Mind the spaces.** YAML uses the spaces at the start of a line to know what belongs to
> what. Copy an existing section and change only the text, and it will work.

---

## Step 3: choose who writes it (the AI)

### Path A: API key (recommended: fully automatic)

1. Create an account on Anthropic's platform: [platform.claude.com](https://platform.claude.com).
2. Under **Billing**, add credits (US$ 5 is enough to start) and, if you like, set a monthly
   spending limit.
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
   - **Repository**: your newspaper repository.
   - **Cloud environment**: the default environment has limited network access and may block
     news sites. Edit the environment and choose **Network access: Full** (or add your feeds'
     domains under **Allowed domains**). Even when blocked, the AI can read the sites with its
     own web tools, just with more effort.
   - **Model**: your choice (Opus writes better; Sonnet uses less of your limit).
4. Click **Create**, then **Run now** to test.

When the task saves the edition to the repository, the GitHub automation builds and delivers
it on its own. On this path you **don't** need the `ANTHROPIC_API_KEY`.

---

## Step 4: the email account that delivers it

The newspaper is delivered from a Gmail account (it can be yours). Gmail doesn't accept your
normal password for automatic sending; it uses an **app password**:

1. **2-Step Verification** must be on for the Google account (Google Account > Security).
2. Open [myaccount.google.com/apppasswords](https://myaccount.google.com/apppasswords).
3. Create a password named "Newspaper" and copy the 16 characters.
4. On GitHub (**Settings > Secrets and variables > Actions**), create two secrets:

| Name | Value |
|---|---|
| `GMAIL_USER` | the Gmail address that will send |
| `GMAIL_APP_PASSWORD` | the 16-character app password |

> Use Outlook or another provider? Also create the `SMTP_SERVER` secret with the server and
> port (e.g. `smtp.office365.com:587`), and use your email and app password in the two above.

---

## Step 5: choose where to receive it

You can turn on more than one under `delivery` in `my-newspaper.yaml`.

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
   them with commas: `me@gmail.com, mom@gmail.com`.
2. In `my-newspaper.yaml`: `email: true`. With `epub_in_email: true`, the EPUB goes along as
   an attachment, to open in Apple Books, Google Play Books or another reader.

The newspaper arrives in the body of the email, in a single column that fits a phone screen,
with the masthead, the main headline, the contents and every section.

### On a web site (all editions on one page)

1. The repository must be **public** (or on a paid GitHub plan).
2. On GitHub: **Settings > Pages > Build and deployment > Source: GitHub Actions**.
3. In `my-newspaper.yaml`: `site: true`.

After the next run, the address appears under **Settings > Pages** (something like
`https://your-username.github.io/my-newspaper/`). Bookmark it on your phone or use **Add to
Home Screen** to get a newspaper icon.

---

## Step 6: your first newspaper

1. Open your repository's **Actions** tab and click **Jornal do dia / Daily newspaper** on the left.
2. Click **Run workflow** (on the right), leave the fields as they are and confirm.
3. In about 3 to 6 minutes the dot turns green ✅. Click the run to see:
   - the steps (if something went wrong, the step turns red with an explanation);
   - under **Artifacts**, the `jornal` file to download the EPUB and the HTML.
4. Check your Kindle (it can take a few minutes to arrive), your email and/or the site.

On path B, run the task with **Run now** at claude.ai/code/routines: when it saves the edition,
the GitHub run starts by itself.

> **Checking the settings only**: if `my-newspaper.yaml` has a mistake, the "Check settings"
> step turns red and tells you what to fix (for example, "section #3 has no 'title'").

> Step names in GitHub show both languages (Portuguese / English), because the same template
> serves both.

---

## Step 7: delivery time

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

---

## Look and illustrations

By default the newspaper has a clean, classic newspaper look: the name in a serif typeface,
rules, contents on the front page and a thin line between stories. You can change the fonts
and add your own illustrations.

### Fonts

In `my-newspaper.yaml`, under `look`:

```yaml
look:
  title_font: "blackletter"   # classic, blackletter (old newspaper) or script
  section_font: "script"      # classic, blackletter or script
```

### Illustrations

All optional. To use them:

1. **Pick the images.** To avoid copyright issues, use public-domain or openly licensed
   images. Good places:
   - [Wikimedia Commons](https://commons.wikimedia.org) (search for "vignette", "fleuron",
     "engraving", "woodcut" or any theme; each file's page states the license);
   - [Old Book Illustrations](https://www.oldbookillustrations.com) (engravings from old books);
   - [The Met Open Access](https://www.metmuseum.org/art/collection/search?showOnly=openAccess) and
     [Art Institute of Chicago](https://www.artic.edu/collection?is_public_domain=1) (filter by public domain);
   - or your own drawings.
2. **Prepare them.** Drawings and engravings work best as **PNG with a transparent background**
   (or on a plain white background, which the newspaper makes transparent by itself), about 400
   to 1000 pixels wide. On the Kindle everything becomes grayscale, so high-contrast images look
   best. To remove an image's background, sites like [remove.bg](https://www.remove.bg) help.
3. **Upload them to the `ilustracoes/` folder** of your repository: open the folder on GitHub
   and use **Add file > Upload files**. Use simple names without spaces (e.g. `bird.png`).
4. **Say where each one goes**, in `my-newspaper.yaml`:

```yaml
look:
  illustrations:
    header: "ilustracoes/bird.png"       # on both sides of the name (the right one is mirrored)
    cover: "ilustracoes/landscape.png"   # large, on the front page, below the headline
    divider: "ilustracoes/branch.png"    # between stories, instead of the thin line
    end: "ilustracoes/star.png"          # at the end of the edition

sections:
  - title: Technology
    illustration: "ilustracoes/gear.png"   # at the top of this section
```

Leave `""` (empty) where you don't want an image. If a path is wrong, the "Check settings"
step tells you which file it couldn't find.

> Tip: for the header, a figure facing right looks nice, because its mirrored copy on the other
> side faces the name. For the divider, an image much wider than tall (a branch, an ornamental
> band) works best.

Header illustrations appear on the Kindle, in the email and on the site; cover, section,
divider and end illustrations appear on the Kindle.

---

## Later: tweaks and ideas

- **Changing the newspaper**: edit `my-newspaper.yaml` anytime. The next edition already comes
  out different. Tip: after a week, reread the editions and refine each section's
  `what_goes_in` ("fewer phone launch stories", "more vegetarian recipes").
- **Asking the AI to change it for you**: open your repository in
  [Claude Code](https://claude.ai/code) and ask in plain English ("add a chess section on
  Sundays", "make the email font bigger").
- **Spending less** (path A): switch the model to `claude-sonnet-5-6`, lower `max_searches` or
  turn `web_search` off.
- **Colors and spacing**: for the email and site they're in `estilo/web.css`; for the Kindle,
  in `estilo/jornal.css`.

Some section ideas, for inspiration:

- **Local listings**: concerts, exhibitions, theater and markets (put the venues' sites under
  `sites` and ask for a "What's on" box).
- **On this day in history**, **A word in another language**, **A seasonal recipe**,
  **Productivity tip**, **A poem**, **Science curiosity**.
- **Serial**: a public-domain book told in chapters, one a day, like old newspapers did.
- **Puzzle of the day**: a riddle, a small crossword or a chess problem (the EPUB draws the
  board; see `guia/FORMAT.en.md`).
- **Your team's results**, **The week's weather**, **New books**.

---

## When something goes wrong

| What happened | What to do |
|---|---|
| The "Check settings" step turned red | Read the message: it names the line or section with the problem. It's almost always an extra/missing space or a colon without quotes. |
| The newspaper came out in Portuguese | Delete `meu-jornal.yaml` (see Step 1). While it exists, it wins. |
| "No ANTHROPIC_API_KEY secret" | Path A: create the secret (Step 3). Path B: that's normal, ignore it. |
| API credit/billing error | Add credits on Anthropic's platform. |
| "The email server refused the login" | `GMAIL_APP_PASSWORD` must be the 16-letter app password, not your normal password. Also check 2-Step Verification. |
| Green run, but nothing on the Kindle | Check that the Gmail is on Amazon's approved e-mail list (Step 5) and that `KINDLE_EMAIL` is right. Delivery can take up to about 10 minutes. |
| "missing secret KINDLE_EMAIL / EMAIL_TO" | Create the secret or turn that delivery off in `my-newspaper.yaml`. |
| A feed didn't open | It shows as a yellow warning; the newspaper still comes out. Check the address or swap the feed. |
| The newspaper didn't come out one day | Look at the Actions tab. To send it again: **Run workflow** with the date. |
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
| `edicoes/` | All editions, one per day (`YYYY-MM-DD.md`) |
| `exemplos/` | Sample editions |
| `prompts/rules.en.md` | The general rules the AI follows (sources, images, format) |
| `rotina/routine-prompt.en.md` | The scheduled task text (path B) |
| `guia/FORMAT.en.md` | The format of an edition, for anyone who wants to write one by hand |
| `scripts/` | The programs: read feeds, write with the AI, build the EPUB and email, send |
| `estilo/` | The look (Kindle and email/site) |
| `ilustracoes/` | Your illustrations (optional) |
| `fontes/` | The newspaper's fonts, all openly licensed |
| `.github/workflows/jornal.yml` | The daily GitHub automation |

## Credits

Old Standard, UnifrakturMaguntia and Pinyon Script fonts, under the SIL Open Font License (see
`fontes/`).

Created by [Bru Z.](https://github.com/bru-z), for noncommercial use (see [`LICENSE`](LICENSE)).
