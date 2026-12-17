# Jornal pessoal feito com IA

Um jornal diário só seu: a IA lê os feeds RSS e sites dos assuntos de que você gosta,
escolhe, confere e resume as notícias, e entrega a edição do dia **no Kindle** (EPUB com capa
de jornal e sumário), **no e-mail** (para ler no celular) e/ou **num site** com todas
as edições. Tudo roda sozinho, de graça, no GitHub; só a IA tem custo (ou usa a sua
assinatura do Claude).

**👉 Comece pelo [TUTORIAL.md](TUTORIAL.md)**: um passo a passo completo, sem precisar programar.

| Kindle | Celular |
|---|---|
| <img src="exemplos/capa-kindle.jpg" width="300"> | <img src="exemplos/celular.png" width="230"> |

## Em resumo

1. **Use this template** para criar a sua cópia.
2. Edite o `meu-jornal.yaml` com seus interesses, seções e feeds.
3. Escolha a IA: uma chave da API (`ANTHROPIC_API_KEY`) ou uma tarefa agendada do Claude Code.
4. Configure os segredos de envio (`GMAIL_USUARIO`, `GMAIL_SENHA_APP`, `KINDLE_EMAIL`, `EMAIL_DESTINO`).
5. Rode **Actions > Jornal do dia > Run workflow** e confira o primeiro jornal.

## Rodar no computador (opcional)

```
python3 -m pip install -r requirements.txt     # e o pandoc instalado
python3 scripts/config.py                      # confere o meu-jornal.yaml
export ANTHROPIC_API_KEY=...                   # caminho A
python3 scripts/escrever_edicao.py             # escreve edicoes/AAAA-MM-DD.md
python3 scripts/montar_epub.py edicoes/AAAA-MM-DD.md -o saida
python3 scripts/montar_html.py email edicoes/AAAA-MM-DD.md -o saida
python3 scripts/montar_html.py site -o site
```

Fontes de licença livre (SIL Open Font License); créditos no fim do
[TUTORIAL.md](TUTORIAL.md#créditos).
