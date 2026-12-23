<img src="exemplos/banner.png" width="100%" alt="Aurora Gazette. Seu jornal diário, escrito por IA. Your daily newspaper, written by AI. Um leitor Kindle e um celular mostram a primeira página de um jornal clássico.">

<p align="center">
  <b><a href="#português">Português</a></b> &nbsp;·&nbsp; <b><a href="#english">English</a></b>
</p>

## Português

A **Aurora Gazette** é um jornal diário só seu. A IA lê os feeds RSS e os sites dos assuntos
de que você gosta, escolhe, confere e resume as notícias, e entrega a edição do dia no
**Kindle**, no **e-mail** ou num **site** com todas as edições.

- 📰 **Cara de jornal de verdade:** capa, manchete, sumário e seções, em EPUB para o Kindle
- 🎯 **Do seu jeito:** nome, seções, fontes, tom e o que deixar de fora, num único arquivo
- ⏰ **Sozinho, todo dia:** roda de graça no GitHub Actions; só a IA tem custo, ou usa a sua assinatura do Claude
- 🌎 **Em português ou em inglês**

| No Kindle | No celular |
|---|---|
| <img src="exemplos/capa-kindle.jpg" width="300" alt="Capa da edição de exemplo no Kindle"> | <img src="exemplos/celular.png" width="230" alt="Edição de exemplo no celular"> |

### Como funciona

<img src="exemplos/como-funciona.svg" width="100%" alt="Seus feeds RSS e o arquivo meu-jornal.yaml vão para o Claude, que escolhe, confere e resume as notícias. A edição do dia, em Markdown, vai para o GitHub Actions, que monta e entrega no Kindle, no e-mail e no site.">

### Crie o seu

**👉 O [TUTORIAL.md](TUTORIAL.md) explica tudo passo a passo, sem precisar programar.** Em resumo:

1. Clique em **Use this template** para criar a sua cópia.
2. Edite o `meu-jornal.yaml` com seus interesses, seções e feeds.
3. Escolha a IA: uma chave da API (`ANTHROPIC_API_KEY`) ou uma tarefa agendada do Claude Code.
4. Configure os segredos de envio (`GMAIL_USUARIO`, `GMAIL_SENHA_APP`, `KINDLE_EMAIL`, `EMAIL_DESTINO`).
5. Rode **Actions > Jornal do dia > Run workflow** e confira o seu primeiro jornal.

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
- 🎯 **Made your way:** name, sections, sources, tone and what to leave out, in a single file
- ⏰ **By itself, every day:** runs for free on GitHub Actions; only the AI has a cost, or it uses your Claude subscription
- 🌎 **In English or in Portuguese**

| On the Kindle | On your phone |
|---|---|
| <img src="exemplos/kindle-cover.jpg" width="300" alt="Sample edition cover on the Kindle"> | <img src="exemplos/phone.png" width="230" alt="Sample edition on a phone"> |

### How it works

<img src="exemplos/how-it-works.svg" width="100%" alt="Your RSS feeds and the my-newspaper.yaml file go to Claude, which picks, checks and summarizes the news. Today's edition, in Markdown, goes to GitHub Actions, which builds it and delivers it to the Kindle, by email and to the website.">

### Make your own

**👉 [TUTORIAL.en.md](TUTORIAL.en.md) explains everything step by step, no coding needed.** In short:

1. Click **Use this template** to create your copy, then **delete `meu-jornal.yaml`** (the Portuguese settings).
2. Edit `my-newspaper.yaml` with your interests, sections and feeds.
3. Pick the AI: an API key (`ANTHROPIC_API_KEY`) or a Claude Code scheduled task.
4. Set the delivery secrets (`GMAIL_USER`, `GMAIL_APP_PASSWORD`, `KINDLE_EMAIL`, `EMAIL_TO`).
5. Run **Actions > Jornal do dia / Daily newspaper > Run workflow** and check your first newspaper.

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

As fontes (`fontes/`) têm licença própria, a SIL Open Font License, e as gravuras são de domínio
público ([créditos](ilustracoes/LEIA-ME.md)). · The fonts (`fontes/`) have their own license, the
SIL Open Font License, and the engravings are in the public domain
([credits](ilustracoes/LEIA-ME.md)).

<p align="center">Feito por · Made by <a href="https://github.com/bru-z">Bru Z.</a> 🩷</p>
