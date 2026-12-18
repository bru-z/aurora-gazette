# Jornal pessoal feito com IA · AI-made personal newspaper

🇧🇷 [Português](#português) · 🇺🇸 [English](#english)

| Kindle | Celular / Phone |
|---|---|
| <img src="exemplos/capa-kindle.jpg" width="300"> | <img src="exemplos/celular.png" width="230"> |

---

## Português

Um jornal diário só seu: a IA lê os feeds RSS e sites dos assuntos de que você gosta,
escolhe, confere e resume as notícias, e entrega a edição do dia **no Kindle** (EPUB com capa
de jornal e sumário), **no e-mail** (para ler no celular) e/ou **num site** com todas as
edições. Tudo roda sozinho, de graça, no GitHub; só a IA tem custo (ou usa a sua
assinatura do Claude).

**👉 Comece pelo [TUTORIAL.md](TUTORIAL.md)**: um passo a passo completo, sem precisar programar.

1. **Use this template** para criar a sua cópia.
2. Edite o `meu-jornal.yaml` com seus interesses, seções e feeds.
3. Escolha a IA: uma chave da API (`ANTHROPIC_API_KEY`) ou uma tarefa agendada do Claude Code.
4. Configure os segredos de envio (`GMAIL_USUARIO`, `GMAIL_SENHA_APP`, `KINDLE_EMAIL`, `EMAIL_DESTINO`).
5. Rode **Actions > Jornal do dia > Run workflow** e confira o primeiro jornal.

---

## English

A daily newspaper that is yours alone: the AI reads the RSS feeds and sites about the topics
you care about, picks, checks and summarizes the news, and delivers the day's edition **to
your Kindle** (EPUB with a newspaper-style cover and contents), **by email** (to read on your
phone) and/or **on a web site** with every edition. It all runs by itself, for free, on
GitHub; only the AI has a cost (or it uses your Claude subscription).

**👉 Start with [TUTORIAL.en.md](TUTORIAL.en.md)**: a complete step-by-step guide, no coding needed.

1. **Use this template** to create your copy, then **delete `meu-jornal.yaml`** (the Portuguese settings).
2. Edit `my-newspaper.yaml` with your interests, sections and feeds.
3. Pick the AI: an API key (`ANTHROPIC_API_KEY`) or a Claude Code scheduled task.
4. Set the delivery secrets (`GMAIL_USER`, `GMAIL_APP_PASSWORD`, `KINDLE_EMAIL`, `EMAIL_TO`).
5. Run **Actions > Daily newspaper > Run workflow** and check your first newspaper.

<img src="exemplos/kindle-cover.jpg" width="260"> <img src="exemplos/phone.png" width="200">

---

## Rodar no computador · Run locally (optional)

```
python3 -m pip install -r requirements.txt     # + pandoc
python3 scripts/config.py                      # confere a configuração / checks the settings
export ANTHROPIC_API_KEY=...                   # caminho A / path A
python3 scripts/escrever_edicao.py             # escreve / writes edicoes/AAAA-MM-DD.md
python3 scripts/montar_epub.py edicoes/AAAA-MM-DD.md -o saida
python3 scripts/montar_html.py email edicoes/AAAA-MM-DD.md -o saida
python3 scripts/montar_html.py site -o site
```

Fontes de licença livre (SIL Open Font License) · Openly licensed fonts (SIL Open Font License).
