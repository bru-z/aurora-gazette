# Make the newspaper your own

*Versão em português: [PERSONALIZAR.md](PERSONALIZAR.md)*

Aurora Gazette is a template: **everything in the newspaper can be done your way**. The topics, the sections,
the sites the news comes from, the images, the typefaces, the tone and even what stays out. You change a single
file, `my-newspaper.yaml`, and the next edition already comes out different.

<img src="exemplos/three-newspapers.jpg" width="100%" alt="Three front pages made with the same template. The Art Notebook, with a blackletter name and an engraving of David. Bytes &amp; Coffee, with a classic name and no image. Set the Table, with a script name and an engraving of a rose.">

*Sample editions, made with the same template. Only the settings change.*

---

## Map: what you can change

| I want to change | Field in `my-newspaper.yaml` | Example |
|---|---|---|
| The name, motto and city | `newspaper` | `name: "Set the Table"` |
| [The topics I like](#1-your-interests) | `reader` > `about` and `likes` | `- plants and gardening` |
| [What I don't want to see](#1-your-interests) | `reader` > `avoid` and `heavy_news` | `- sports` |
| [The sections, and on which days they run](#2-the-sections) | `sections` | `days: [sat, sun]` |
| [The sites the news comes from](#3-where-the-news-comes-from) | `feeds` and `sites`, in each section | `- https://www.theverge.com/rss/index.xml` |
| [The newspaper's fixed images](#fixed-images) | `look` > `illustrations`, and `illustration` | `cover: "ilustracoes/rosa.png"` |
| [The images in each story](#story-images) | `look` > `story_images` | `"one per section, paintings only"` |
| [The typefaces of the titles](#5-the-typefaces) | `look` > `title_font` and `section_font` | `"script"` |
| [The tone, length and language](#6-the-tone-length-and-language) | `reader` and `newspaper` | `reading_time: "10 minutes"` |
| A quote on the front page | `quote_of_the_day` | `"a proverb, with its origin"` |

**How to edit:** in your repository, click `my-newspaper.yaml`, then the pencil (✏️), change whatever you like and
click **Commit changes**.

**Not sure where to start?** Use a [ready-made example](#7-start-from-a-ready-made-example) or
[ask an AI to fill it in for you](#8-ask-an-ai-to-fill-it-in-for-you).

---

## 1. Your interests

This is the part that changes the newspaper the most. Write as if you were telling a journalist friend what you
want to read:

```yaml
reader:
  name: "Clara"
  about: >
    Clara teaches history, visits museums whenever she travels and likes to understand
    what she is looking at.
  likes:
    - classical sculpture and Renaissance painting
    - museum exhibitions
  avoid:
    - auctions and art prices
    - party politics
  heavy_news: "Wars and crimes stay out."
```

The more specific, the better:

| Instead of | Write |
|---|---|
| `- music` | `- old jazz and free concerts in Chicago` |
| `- technology` | `- AI that helps at work` |
| `- sports` | `- women's volleyball and running for beginners` |

Any topic works: chess, astronomy, embroidery, your team, the books you are reading, an exam you are studying for.

## 2. The sections

Each section has a title, an explanation of what goes in it and, if you like, the days it runs. Delete the ones that
came with the template, change the order and make your own:

```yaml
sections:
  - title: Recipe of the day
    what_goes_in: >
      A recipe with up to 8 ingredients, with amounts, time and steps.

  - title: Exhibitions
    days: [thu, fri, sat]            # without this line, it runs every day
    what_goes_in: 2 to 4 exhibitions now open in Chicago, with venue and dates.
```

`what_goes_in` is a request to the AI. Say **how many** stories, **what kind** and **how** you want them told.

**Sections with no news work too.** A few ideas:

- **Artwork of the day**, **A poem**, **On this day in history**, **A word in another language**
- **Seasonal recipe**, **What to plant this month**, **Productivity tip**
- **What's on in your city**: put the venues' sites in `sites` and ask for the "What's on" box
- **Serial**: a public-domain book told in chapters, one a day
- **Challenge of the day**: a riddle or a chess problem (the EPUB draws the board; see `guia/FORMAT.en.md`)

## 3. Where the news comes from

You choose the sites. Each section can have its own:

```yaml
  - title: Technology
    what_goes_in: 3 to 5 stories, saying what changes in practice.
    feeds:                                  # RSS addresses
      - https://www.theverge.com/rss/index.xml
    sites:                                  # pages the AI may open to look things up
      - https://www.artic.edu/exhibitions
```

**RSS** is an address that lists a site's new stories. To find it:

- Try the site address with `/feed` or `/rss` at the end, like `https://example.com/feed/`.
- Look on the site for an orange icon or an "RSS" link.
- **For any topic**, use Google News:
  `https://news.google.com/rss/search?q=YOUR+TOPIC&hl=en-US&gl=US&ceid=US:en`
  (replace `YOUR+TOPIC` with `gardening`, for example).
- Many newsletters have one too. Substack ones use `https://name.substack.com/feed`.

A few to start with:

| Topic | Feed |
|---|---|
| Technology | `https://www.theverge.com/rss/index.xml` |
| Technology and AI | `https://www.technologyreview.com/feed/` |
| Economy | `https://feeds.npr.org/1017/rss.xml` |
| World | `https://feeds.bbci.co.uk/news/world/rss.xml` |
| Programming | `https://stackoverflow.blog/feed/`, `https://hnrss.org/best` |

## 4. The images

The newspaper can have two kinds of image, together or separately. It also looks good with none at all.

<img src="exemplos/fixed-and-story-images.jpg" width="100%" alt="The Artwork of the day section. The small engraving below the section title is a fixed image: you choose it once and it shows in every edition. The framed bust of David is the story image: it changes every day, to suit the text.">

### Fixed images

These are the ones **you choose** and that repeat in every edition, as the newspaper's identity.

1. **Pick the image.** It can be your own drawing or photo, or something in the public domain. Good places:
   - [Wikimedia Commons](https://commons.wikimedia.org): search for "engraving", "vignette" or any theme, and check
     the license on the file's page;
   - [Old Book Illustrations](https://www.oldbookillustrations.com): engravings from old books;
   - [The Met](https://www.metmuseum.org/art/collection/search?showOnly=openAccess) and
     [Art Institute of Chicago](https://www.artic.edu/collection?is_public_domain=1), with the public-domain filter.
2. **Upload it to the `ilustracoes/` folder** of your repository, with **Add file > Upload files**. Use a simple name,
   with no spaces or accents, like `bird.png`.
3. **Say where it goes**, in `my-newspaper.yaml`:

```yaml
look:
  illustrations:
    header: "ilustracoes/bird.png"          # on both sides of the newspaper's name
    cover: "ilustracoes/busto-davi.png"     # large, on the front page
    divider: "ilustracoes/friso-rosas.png"  # between stories
    end: ""                                 # empty: no image

sections:
  - title: Recipe of the day
    illustration: "ilustracoes/rosa.png"    # at the top of this section
```

| Place | Kindle | Email | Site |
|---|:-:|:-:|:-:|
| Header | ✅ | ✅ | ✅ |
| Cover, sections, divider and end | ✅ | — | — |

Four engravings already come in the folder for you to try: `busto-davi.png`, `rosa.png`, `sol.png` and
`friso-rosas.png`.

> **To make it look good:** use drawings and engravings in PNG with a transparent or white background, 400 to 1000
> pixels a side. On the Kindle everything turns into shades of gray, so prefer images with good contrast. In the
> header, use a figure facing right: the copy on the other side is mirrored, and both look at the name. For the
> divider, prefer an image much wider than it is tall.

### Story images

These are the ones **the AI looks for each day**, to suit the topic: the painting a story talks about, an old portrait
of a writer, the engraving of a plant. You say what you prefer, in your own words:

```yaml
look:
  story_images: "one per section, preferably old paintings and engravings"
```

| I want | Write |
|---|---|
| Lots of images | `"one in every story"` |
| Only one kind | `"paintings and sculptures only"` or `"botanical engravings only"` |
| Only in some sections | `"only in the Artwork of the day section"` |
| Text only | `"none"` |

You can also ask within a section, in `what_goes_in`: "always with an image of the work and the name of the museum".

- The AI uses **only public-domain or openly licensed images**: it checks the license on the image's page and adds
  the credit below. Photos from news sites stay out, for copyright reasons.
- On the Kindle they come out in shades of gray, and paintings get a frame. In the email and on the site they are in color.
- If an image doesn't open, the story runs without it on the Kindle.

## 5. The typefaces

The newspaper's name and the section titles can have three styles:

```yaml
look:
  title_font: "blackletter"   # classic, blackletter (old newspaper) or script
  section_font: "classic"     # the same options
```

In the picture at the top of this page, The Art Notebook uses `blackletter`, Bytes & Coffee uses `classic` and Set the
Table uses `script`. The text of the stories follows the typeface you chose on your Kindle.

| Typeface | Kindle | Email | Site |
|---|:-:|:-:|:-:|
| Newspaper's name | ✅ | ✅ | ✅ |
| Section titles | ✅ | — | ✅ |

In the email, section titles always use the regular typeface, because almost no email app shows any other.

## 6. The tone, length and language

```yaml
reader:
  tone: "warm and calm, like a chat in the kitchen"
  reading_time: "10 minutes"

newspaper:
  language: "English"
```

- **`tone`**: "direct, no jargon", "good-humored", "like an old newspaper".
- **`reading_time`**: the AI adjusts how many stories go in and how long they are.
- **`language`**: the language the newspaper is written in, even if the news comes in another one.

## 7. Start from a ready-made example

Open the one closest to you, copy everything into your `my-newspaper.yaml` and change whatever you like:

| Example | For people who like | Images | Name typeface |
|---|---|---|---|
| [`art-and-history.yaml`](exemplos/modelos/art-and-history.yaml) | Museums, history and books | One in every story | Blackletter |
| [`technology-and-career.yaml`](exemplos/modelos/technology-and-career.yaml) | AI, programming and work | None | Classic |
| [`home-and-kitchen.yaml`](exemplos/modelos/home-and-kitchen.yaml) | Recipes, gardening and good news | A few, engravings only | Script |

## 8. Ask an AI to fill it in for you

If you would rather talk than edit the file, open a chat with the AI you use (Claude, ChatGPT, Gemini, Grok...), paste this request and, below it, the contents
of your `my-newspaper.yaml`:

```
I want to personalize my newspaper. The settings file is below.

Ask me one question at a time, up to 8 in total, about: my interests, what I don't want to
see, the sections and the days they run, where the news comes from, the images (fixed and in
the stories), the typefaces, the tone and the reading time.

Then give me back the whole file, ready to paste. Do not change the field names or the spaces
at the start of the lines. Only use RSS addresses you have checked exist.
```

Copy the answer into `my-newspaper.yaml` and save.

---

## After you change it

- The change takes effect from the next edition on. To see it right away, delete today's file in the `edicoes` folder,
  if there is one, and [run the newspaper again](TUTORIAL.en.md#step-6-your-first-newspaper).
- If there is a typo, the "Check settings" step, under the **Actions** tab, turns red and says what to fix.
- Read it for a week and fine-tune: "fewer phone launches", "more vegetarian recipes".
- Want to change colors, margins or something not listed here? The styles are in `estilo/`, and you can ask for the
  change in plain words in [Claude Code](https://claude.ai/code).

Haven't set yours up yet? Start with [TUTORIAL.en.md](TUTORIAL.en.md).
