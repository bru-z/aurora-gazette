<img src="exemplos/banner.png" width="100%" alt="Aurora Gazette. Seu jornal diário, escrito por IA. Your daily newspaper, written by AI. Um leitor Kindle e um celular mostram a primeira página de um jornal clássico.">

<p align="center">
  <b><a href="#português">Português</a></b> &nbsp;·&nbsp; <b><a href="#english">English</a></b>
</p>

## Português

A **Aurora Gazette** é um jornal diário só seu. A IA lê os feeds RSS e os sites dos assuntos
de que você gosta, escolhe, confere e resume as notícias, e entrega a edição do dia no
**Kindle**, no **e-mail** ou num **site** com todas as edições.

- 📰 **Cara de jornal de verdade:** capa, manchete, sumário e seções, em EPUB para o Kindle
- 🎯 **Do seu jeito:** você escolhe os assuntos, as seções, os sites de onde vêm as notícias, as imagens, as letras e o tom, num único arquivo
- ⏰ **Sozinho, todo dia:** roda de graça no GitHub Actions; só a IA tem custo, ou usa a sua assinatura do Claude
- 🌎 **Em português ou em inglês**

> [!IMPORTANT]
> **A parte automática foi feita para o Claude**, com a assinatura paga ou com uma chave da API.
> Quem usa **ChatGPT, Gemini, Grok** ou outra IA também consegue montar o jornal, mas precisa colar a edição
> à mão ou adaptar, e uma chave da API dessas outras IAs ainda não funciona aqui.
> [Veja qual é o seu caso](TUTORIAL.md#qual-ia-eu-posso-usar) antes de começar.

| No Kindle | No celular |
|---|---|
| <img src="exemplos/capa-kindle.jpg" width="300" alt="Capa da edição de exemplo no Kindle"> | <img src="exemplos/celular.png" width="230" alt="Edição de exemplo no celular"> |

### Deixe com a sua cara

O jornal é um modelo: você troca o que quiser pelos **seus interesses**. Estes três saíram do mesmo projeto.

<img src="exemplos/tres-jornais.jpg" width="100%" alt="Três primeiras páginas de exemplo: Caderno de Arte, com letra gótica e a gravura do Davi; Bytes &amp; Café, com letra clássica e sem imagem; Mesa Posta, com letra cursiva e a gravura de uma rosa.">

| Você escolhe | Por exemplo |
|---|---|
| **Os assuntos** | Arte, tecnologia, receitas, o seu time, xadrez, e também o que fica de fora |
| **As seções** | "Obra do dia", "Receita da estação", só no fim de semana ou todo dia |
| **De onde vêm as notícias** | Os sites de que você gosta, ou qualquer assunto pelo Google Notícias |
| **As imagens fixas** | Um desenho seu no cabeçalho e, no Kindle, também na capa e em cada seção |
| **As imagens das matérias** | A IA procura uma que combine com o texto: pinturas, gravuras, retratos, ou nenhuma |
| **As letras e o tom** | Clássica, gótica ou cursiva; sério, leve ou bem-humorado |

**👉 O [PERSONALIZAR.md](PERSONALIZAR.md) mostra como mudar cada coisa**, tem três modelos prontos para copiar e um
pedido para a IA preencher tudo por você, conversando.

### Como funciona

<img src="exemplos/como-funciona.svg" width="100%" alt="Seus feeds RSS e o arquivo meu-jornal.yaml vão para o Claude, que escolhe, confere e resume as notícias. A edição do dia, em Markdown, vai para o GitHub Actions, que monta e entrega no Kindle, no e-mail e no site.">

### Crie o seu

**👉 O [TUTORIAL.md](TUTORIAL.md) explica tudo passo a passo, sem precisar programar.** Em resumo:

1. Clique em **Use this template** para criar a sua cópia, e escolha **Private** para o seu jornal não ficar aberto na internet.
2. Edite o `meu-jornal.yaml` com os seus interesses, seções, sites e imagens ([veja como](PERSONALIZAR.md)).
3. Escolha a IA: uma chave da API do Claude (`ANTHROPIC_API_KEY`) ou uma tarefa agendada do Claude Code. Usa outra? [Veja como](TUTORIAL.md#caminho-c-outra-ia-chatgpt-gemini-grok).
4. Configure os segredos de envio (`GMAIL_USUARIO`, `GMAIL_SENHA_APP`, `KINDLE_EMAIL`, `EMAIL_DESTINO`) e desligue no `meu-jornal.yaml` as entregas que não for usar.
5. Rode **Actions > Jornal do dia > Run workflow** (ou **Run now**, na tarefa agendada do Claude) e confira o seu primeiro jornal.

### Como foi feito

| Parte | Tecnologia |
|---|---|
| Escrita das edições | API do Claude, com busca na web |
| Leitura das notícias | Python e feedparser |
| Capa e ilustrações | Pillow |
| EPUB, e-mail e site | pandoc, HTML e CSS |
| Automação e publicação | GitHub Actions e GitHub Pages |

---

## English

**Aurora Gazette** is a daily newspaper that is yours alone. The AI reads the RSS feeds and
sites about the topics you care about, picks, checks and summarizes the news, and delivers
the day's edition to your **Kindle**, by **email** or on a **website** with every edition.

- 📰 **Looks like a real newspaper:** front page, headline, contents and sections, as an EPUB for the Kindle
- 🎯 **Made your way:** you choose the topics, the sections, the sites the news comes from, the images, the typefaces and the tone, in a single file
- ⏰ **By itself, every day:** runs for free on GitHub Actions; only the AI has a cost, or it uses your Claude subscription
- 🌎 **In English or in Portuguese**

> [!IMPORTANT]
> **The automatic part was made for Claude**, with a paid subscription or an API key.
> If you use **ChatGPT, Gemini, Grok** or another AI you can still make the newspaper, but you need to paste each
> edition by hand or adapt it, and an API key from those other AIs does not work here yet.
> [See which case is yours](TUTORIAL.en.md#which-ai-can-i-use) before you start.

| On the Kindle | On your phone |
|---|---|
| <img src="exemplos/kindle-cover.jpg" width="300" alt="Sample edition cover on the Kindle"> | <img src="exemplos/phone.png" width="230" alt="Sample edition on a phone"> |

### Make it your own

The newspaper is a template: you replace anything you like with **your own interests**. These three came from the
same project.

<img src="exemplos/three-newspapers.jpg" width="100%" alt="Three sample front pages: The Art Notebook, with a blackletter name and an engraving of David; Bytes &amp; Coffee, with a classic name and no image; Set the Table, with a script name and an engraving of a rose.">

| You choose | For example |
|---|---|
| **The topics** | Art, technology, recipes, your team, chess, and also what stays out |
| **The sections** | "Artwork of the day", "Seasonal recipe", on weekends only or every day |
| **Where the news comes from** | The sites you like, or any topic through Google News |
| **The fixed images** | A drawing of yours in the header and, on the Kindle, also on the cover and in each section |
| **The story images** | The AI looks for one that suits the text: paintings, engravings, portraits, or none |
| **The typefaces and the tone** | Classic, blackletter or script; serious, light or good-humored |

**👉 [PERSONALIZE.en.md](PERSONALIZE.en.md) shows how to change each thing**, has three ready-made examples to copy and
a request that lets an AI fill it all in for you, by chatting.

### How it works

<img src="exemplos/how-it-works.svg" width="100%" alt="Your RSS feeds and the my-newspaper.yaml file go to Claude, which picks, checks and summarizes the news. Today's edition, in Markdown, goes to GitHub Actions, which builds it and delivers it to the Kindle, by email and to the website.">

### Make your own

**👉 [TUTORIAL.en.md](TUTORIAL.en.md) explains everything step by step, no coding needed.** In short:

1. Click **Use this template** to create your copy, choosing **Private** so your newspaper isn't open on the internet. Then **delete `meu-jornal.yaml`** (the Portuguese settings).
2. Edit `my-newspaper.yaml` with your interests, sections, sites and images ([see how](PERSONALIZE.en.md)).
3. Pick the AI: a Claude API key (`ANTHROPIC_API_KEY`) or a Claude Code scheduled task. Using another one? [See how](TUTORIAL.en.md#path-c-another-ai-chatgpt-gemini-grok).
4. Set the delivery secrets (`GMAIL_USER`, `GMAIL_APP_PASSWORD`, `KINDLE_EMAIL`, `EMAIL_TO`) and turn off in `my-newspaper.yaml` the deliveries you won't use.
5. Run **Actions > Jornal do dia / Daily newspaper > Run workflow** (or **Run now**, in the Claude scheduled task) and check your first newspaper.

### How it was built

| Part | Technology |
|---|---|
| Writing the editions | Claude API, with web search |
| Reading the news | Python and feedparser |
| Cover and illustrations | Pillow |
| EPUB, email and website | pandoc, HTML and CSS |
| Automation and publishing | GitHub Actions and GitHub Pages |

---

<details>
<summary><b>Rodar no computador · Run locally</b></summary>

```
python3 -m pip install -r requirements.txt     # + pandoc
python3 scripts/config.py                      # confere a configuração / checks the settings
export ANTHROPIC_API_KEY=...                   # caminho A / path A
python3 scripts/escrever_edicao.py             # escreve / writes edicoes/AAAA-MM-DD.md
python3 scripts/conferir.py edicoes/AAAA-MM-DD.md   # confere se está completa / checks it's complete
python3 scripts/montar_epub.py edicoes/AAAA-MM-DD.md -o saida
python3 scripts/montar_html.py email edicoes/AAAA-MM-DD.md -o saida
python3 scripts/montar_html.py site -o site
```

</details>

## Créditos e licença · Credits and license

🇧🇷 Projeto criado por **[Bru Z.](https://github.com/bru-z)** Você pode usar, copiar e adaptar para
fins **não comerciais**, como o seu jornal pessoal, mantendo o arquivo [LICENSE](LICENSE) e o
crédito. **Uso comercial não é permitido** sem autorização: não venda o código nem um serviço
feito com ele. Vale a [PolyForm Noncommercial 1.0.0](LICENSE).

🇺🇸 Created by **[Bru Z.](https://github.com/bru-z)** You may use, copy and adapt it for
**noncommercial** purposes, such as your own personal newspaper, as long as you keep the
[LICENSE](LICENSE) file and the credit. **Commercial use is not allowed** without permission: do
not sell the code or a service built with it. Licensed under
[PolyForm Noncommercial 1.0.0](LICENSE).

As fontes (`fontes/`) têm licença própria, a SIL Open Font License. A origem de cada gravura está nos
[créditos](ilustracoes/LEIA-ME.md). · The fonts (`fontes/`) have their own license, the
SIL Open Font License. Where each engraving comes from is in the
[credits](ilustracoes/LEIA-ME.md).

<p align="center">Feito por · Made by <a href="https://github.com/bru-z">Bru Z.</a> 🩷</p>
