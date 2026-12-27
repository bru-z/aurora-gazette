# Format of an edition

*Em português: [FORMATO.md](FORMATO.md)*

Each edition is a file `edicoes/YYYY-MM-DD.md`. On the automatic path the AI already
writes in this format; this guide is for another AI or for anyone who wants to write or fix one by hand. See
`exemplos/2027-01-04.en.md` for a complete example.

## Header (required)

The field names stay in Portuguese, even in English editions:

```yaml
---
data: 2027-01-04                 # date
manchete: Main headline of the day (up to ~90 characters)
linha_fina: One sentence that completes the headline (optional)
chamadas:                        # up to 3 short teasers for the front page
  - First teaser
  - Second teaser
  - Third teaser
frase_do_dia:                    # quote of the day (optional)
  texto: The quote, without quotation marks
  autor: Author, work
---
```

If a text has a colon (`:`), put it in quotes. The `data` must be the same date as the file name.

## Body

- Each section starts with `# Section name`. The front-page and Kindle contents come from these.
  If the section has an `illustration` in `my-newspaper.yaml`, it goes in below the title.
- Each story starts with `## Headline`. Right below, an optional standfirst in italics: `*text*`.
- End each story with the source link: `[Source name](https://...)`.
- Subheadings inside a long story: `### Subheading`.
- Labels at the end of a headline: `[New]{.selo}` or `[Last days]{.selo}`.
- Quotes: lines starting with `> `.
- A short-news section goes inside `::: mundo` … `:::` (slightly smaller type).
- A list of events or releases: inside `::: em-cartaz` … `:::`, one line per item
  (`- **Name** · Venue · dates`). It becomes the "What's on" box.

## Images

On a line of their own, with a blank line before and after:

```
![Caption. [Credit: Museum X, public domain]{.credito}](https://direct-image-address.jpg)
```

On the Kindle, the image is downloaded, turned grayscale and either gets a simple frame
(paintings and photos) or goes in without a background (engravings and drawings on a light
background). To choose, put `{.moldura}` (frame) or `{.recorte}` (cut-out) right after the `)`.
Logo: `{.logo}` (comes out small). On Wikimedia Commons, use the original file or the 960px
thumbnail. If the image doesn't download, it's simply left out. Only
use public-domain or openly licensed images, and check the license on each one's page. For CC BY and CC BY-SA,
the credit must have the author, the license and the link:
`[Photo: Author's name, [CC BY-SA 4.0](https://image-page)]{.credito}`.

## Chess board (optional)

For a chess section, the EPUB draws the board from the position (FEN):

````
```tabuleiro
fen: r1bqkbnr/pppp1ppp/2n5/4p3/4P3/5N2/PPPP1PPP/RNBQKB1R w KQkq - 2 3
legenda: White to play and win material.
```
````

(The board isn't drawn in the email or on the site yet.)

## Check before saving

```
python3 -m pip install -r requirements.txt   # and pandoc installed
python3 scripts/conferir.py edicoes/YYYY-MM-DD.md      # tells you if something is missing or left over
python3 scripts/montar_epub.py edicoes/YYYY-MM-DD.md -o out
python3 scripts/montar_html.py email edicoes/YYYY-MM-DD.md -o out
```
