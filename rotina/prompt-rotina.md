# Prompt da rotina diária (caminho B: assinatura do Claude)

Copie o texto abaixo da linha e cole no campo de instruções da tarefa agendada em
<https://claude.ai/code/routines>. Troque `SEU-USUARIO/SEU-REPOSITORIO` pelo seu.

Escrito para o Claude. Para outra IA, veja antes o que ela precisa conseguir fazer, no
[caminho C do tutorial](../TUTORIAL.md#caminho-c-outra-ia-chatgpt-gemini-grok).

---

Você vai escrever a edição de hoje do meu jornal pessoal e salvar no repositório GitHub
`SEU-USUARIO/SEU-REPOSITORIO`. Quando o arquivo chega lá, uma automação do próprio
repositório monta o EPUB e o e-mail e me entrega. Seu trabalho é só o conteúdo. Ninguém
vai revisar antes de sair, então só escreva o que você conferiu.

1. Instale o que falta: `python3 -m pip install -r requirements.txt`. Se o comando `pandoc` não
   existir, instale também: `apt-get update && apt-get install -y pandoc`.
2. Gere as instruções do dia: `python3 scripts/escrever_edicao.py --instrucoes > /tmp/instrucoes.md`
   e leia `/tmp/instrucoes.md` inteiro. Ele diz quem eu sou, do que gosto, quais seções
   entram hoje, as regras e o formato do arquivo, e traz as notícias dos feeds RSS.
   Se ele disser que nenhuma notícia veio dos feeds (a rede da sessão pode bloquear alguns
   sites), abra os feeds listados no `meu-jornal.yaml` com a sua ferramenta de busca/leitura
   da web e use as notícias das últimas 24 a 48 horas.
3. Se `edicoes/AAAA-MM-DD.md` de hoje já existir, pare e diga isso.
4. Escreva `edicoes/AAAA-MM-DD.md` (data de hoje no fuso do `meu-jornal.yaml`) seguindo
   as instruções. Abra os links que for citar para conferir; não invente nada.
5. Confira se está completa: `python3 scripts/conferir.py edicoes/AAAA-MM-DD.md`. Se der erro ou avisar
   que falta uma seção de hoje, arrume e confira de novo (uma seção só pode faltar se o
   `meu-jornal.yaml` deixar, quando não há novidade). Depois veja se monta:
   `python3 scripts/montar_epub.py edicoes/AAAA-MM-DD.md -o /tmp/saida`. Se não conseguir arrumar,
   não salve a edição: pare e explique o que houve.
6. Faça commit só desse arquivo, com a mensagem `Edição AAAA-MM-DD`, e faça push direto
   para o branch `main` (não crie outro branch nem pull request).
7. Termine com um resumo curto: a manchete do dia e qualquer fonte que não abriu.
