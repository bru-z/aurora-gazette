# Tutorial: monte o seu jornal pessoal feito com IA

*English version: [TUTORIAL.en.md](TUTORIAL.en.md)*

Todo dia de manhã, um jornal só seu, com os assuntos de que você gosta, escrito e resumido
por IA e entregue onde você preferir: **no Kindle**, **no e-mail** (para ler no celular) e/ou
**numa página na web**. Este tutorial leva você do zero até o primeiro jornal, sem precisar
saber programar. Separe uns 40 minutos para fazer tudo com calma.

---

## Sumário

1. [Como funciona](#1-como-funciona)
2. [O que você precisa](#2-o-que-você-precisa)
3. [Passo 1: crie a sua cópia do jornal](#passo-1-crie-a-sua-cópia-do-jornal)
4. [Passo 2: conte ao jornal quem você é](#passo-2-conte-ao-jornal-quem-você-é)
5. [Passo 3: escolha quem escreve o jornal (a IA)](#passo-3-escolha-quem-escreve-o-jornal-a-ia)
6. [Passo 4: o e-mail que faz as entregas](#passo-4-o-e-mail-que-faz-as-entregas)
7. [Passo 5: escolha onde quer receber](#passo-5-escolha-onde-quer-receber)
8. [Passo 6: o primeiro jornal](#passo-6-o-primeiro-jornal)
9. [Passo 7: o horário da entrega](#passo-7-o-horário-da-entrega)
10. [Visual e ilustrações](#visual-e-ilustrações)
11. [Depois: ajustes e ideias](#depois-ajustes-e-ideias)
12. [Quando algo dá errado](#quando-algo-dá-errado)

---

## 1. Como funciona

```
  Seus feeds RSS ──┐
  e a web          │      ┌──────────────┐      ┌───────────────┐      ┌──► Kindle (EPUB)
                   ├────► │  IA (Claude) │ ───► │ edição do dia │ ───► ├──► E-mail no celular
  meu-jornal.yaml ─┘      │ lê, filtra e │      │   (arquivo)   │      └──► Site com as edições
  (seus interesses)       │    resume    │      └───────────────┘
                          └──────────────┘
```

Tudo mora num **repositório do GitHub** (uma pasta na nuvem com os arquivos do jornal).
Todo dia, no horário que você escolher:

1. A IA lê as notícias novas dos **feeds RSS** que você indicou (quase todo site de notícia
   tem um) e, se quiser, pesquisa na web.
2. Ela escolhe o que combina com você, confere e escreve a edição do dia em seções, com
   manchete, sumário e o link de cada fonte.
3. Uma automação gratuita do GitHub (o **GitHub Actions**) transforma a edição num livrinho
   EPUB com capa de jornal e sumário, numa versão para e-mail e numa página da web, e entrega.

Você só mexe em **um arquivo**, o `meu-jornal.yaml`, que diz quem você é e do que gosta.

---

## 2. O que você precisa

| O quê | Para quê | Custa |
|---|---|---|
| Conta no **GitHub** ([github.com](https://github.com)) | Guardar o jornal e rodar a automação | Grátis |
| Conta no **Gmail** (pode ser a sua) | Enviar o jornal para o Kindle e para o seu e-mail | Grátis |
| **Claude** (escolha um dos dois caminhos no Passo 3) | A IA que escreve | Veja abaixo |
| Kindle ou app Kindle (opcional) | Ler no Kindle | — |

**Quanto custa a IA?** Há dois caminhos:

- **Caminho A, chave da API** (o mais automático): você paga pelo uso, com créditos
  pré-pagos na plataforma da Anthropic. Uma edição de uns 15 minutos de leitura custa, em
  média, **algo entre US$ 0,20 e US$ 0,60 com o modelo `claude-opus-5-6`** (o padrão), ou
  mais ou menos a metade com o `claude-sonnet-5-6`. Isso dá por volta de US$ 6 a 18 por mês
  com o Opus. São estimativas: o valor real depende do tamanho do jornal, de quantos feeds
  você usa e de quantas buscas na web a IA faz. Você define um limite de gasto e vê o
  consumo de cada dia no painel.
- **Caminho B, assinatura do Claude** (Pro, Max, Team ou Enterprise): se você já assina, uma
  *tarefa agendada* do Claude Code escreve o jornal todo dia, sem custo extra além da
  assinatura (as execuções contam no limite de uso do seu plano).

GitHub e Gmail são gratuitos para esse uso.

---

## Passo 1: crie a sua cópia do jornal

1. Entre no GitHub (crie a conta se ainda não tiver).
2. Abra o repositório modelo e clique no botão verde **Use this template > Create a new repository**.
3. Dê um nome (ex.: `meu-jornal`) e escolha:
   - **Private** (privado): só você vê seus interesses e edições. Dá para usar Kindle e e-mail
     normalmente. O site (GitHub Pages) num repositório privado só funciona em planos pagos
     do GitHub.
   - **Public** (público): qualquer pessoa com o link pode ver os arquivos e as edições. Use
     se quiser o site gratuito.
4. Clique em **Create repository**. Pronto: a partir daqui, tudo acontece na **sua** cópia.

> O modelo funciona em português e em inglês. O arquivo `my-newspaper.yaml` é a configuração
> em inglês: pode ignorar ou apagar. Enquanto o `meu-jornal.yaml` existir, vale ele.

> Sem o botão "Use this template"? Use **Fork** (canto superior direito). Num fork, abra a
> aba **Actions** e clique em **I understand my workflows, go ahead and enable them**.

---

## Passo 2: conte ao jornal quem você é

No seu repositório, clique no arquivo **`meu-jornal.yaml`** e depois no **lápis** (✏️,
"Edit this file"). Mude o que quiser e, no fim, clique em **Commit changes**.

O arquivo é todo comentado. As partes principais:

### `jornal`: nome e cidade

```yaml
jornal:
  nome: "A Gazeta da Manhã"
  lema: "Notícias · Ideias · Cultura"
  cidade: "Belo Horizonte"
  fuso_horario: "America/Sao_Paulo"
```

O nome sai em destaque no alto da capa. O fuso define qual é "hoje"
(Brasília é `America/Sao_Paulo`; Manaus é `America/Manaus`; Lisboa é `Europe/Lisbon`).

### `leitor`: quem você é

Esta é a parte que mais faz diferença. Escreva como se estivesse contando a um amigo
jornalista o que você quer ler:

```yaml
leitor:
  nome: "Ana"
  sobre: >
    Ana trabalha com marketing digital, cozinha nos fins de semana e está
    aprendendo a investir.
  gosta_de:
    - ferramentas de IA para o trabalho
    - receitas práticas
  evitar:
    - futebol
    - fofoca de celebridade
  noticias_pesadas: >
    Guerras e tragédias ficam de fora; só o essencial, em poucas linhas.
  tom: "claro e leve"
  tempo_de_leitura: "15 minutos"
```

### `secoes`: as seções do jornal

Cada seção tem um título e uma explicação do que entra nela. Seja específico: "3 notícias
de tecnologia, sempre dizendo o que muda na prática" funciona melhor que "tecnologia".

```yaml
secoes:
  - titulo: Na cozinha
    dias: [sab, dom]          # opcional: só no fim de semana
    o_que_entra: >
      Uma receita prática com ingredientes da estação, com ingredientes e modo de preparo.
    feeds:                    # opcional: de onde vêm as notícias
      - https://site-de-receitas.com/feed/
```

- **`dias`**: deixe de fora para sair todo dia. Use `seg, ter, qua, qui, sex, sab, dom`.
- **`ilustracao`**: opcional, uma imagem sua no topo da seção (veja
  [Visual e ilustrações](#visual-e-ilustrações)).
- **`feeds`**: endereços de RSS (veja abaixo como achar).
- **`sites`**: páginas que a IA pode abrir para procurar (útil para agenda cultural).

**Seção sem feed também vale!** "Receita do dia", "Uma palavra em inglês por dia", "Neste
dia na história", "Um poema" ou "Dica de produtividade" não precisam de notícia: a IA escreve
a partir do que sabe e pesquisa (com a busca na web ligada).

### Como achar o feed RSS de um site

- Tente o endereço do site com `/feed` ou `/rss` no fim (ex.: `https://tecnoblog.net/feed/`).
- Procure no site um ícone laranja de RSS ou um link "RSS".
- **Truque do Google Notícias**: para qualquer assunto, use
  `https://news.google.com/rss/search?q=SEU+ASSUNTO&hl=pt-BR&gl=BR&ceid=BR:pt-419`
  (troque `SEU+ASSUNTO` por, por exemplo, `jardinagem` ou `"inteligência artificial"`).
- Newsletters que só chegam por e-mail: muitas têm uma versão web com RSS (as do Substack
  têm: `https://nome.substack.com/feed`).

Alguns feeds bons para começar:

| Assunto | Feed |
|---|---|
| Tecnologia | `https://tecnoblog.net/feed/` |
| Tecnologia e IA (inglês) | `https://www.technologyreview.com/feed/` |
| Economia e investimentos | `https://www.infomoney.com.br/feed/` |
| Mundo | `https://feeds.bbci.co.uk/portuguese/rss.xml` |
| Programação (inglês) | `https://stackoverflow.blog/feed/`, `https://hnrss.org/best` |

### `frase_do_dia`, `ia`, `entrega` e `visual`

- `frase_do_dia`: se quiser uma frase num quadro na capa, tire o `#` do começo da linha e
  diga que tipo de frase quer (de um escritor, um provérbio, um versículo...).
- `ia`: o modelo e quanto ele pensa (só para o caminho A). `pesquisar_na_web: true` deixa
  a IA buscar além dos feeds.
- `entrega`: ligue (`true`) ou desligue (`false`) Kindle, e-mail e site.
- `visual`: as fontes e as ilustrações opcionais (veja
  [Visual e ilustrações](#visual-e-ilustrações)).

> **Cuidado com os espaços.** O YAML usa os espaços do começo da linha para saber o que está
> dentro do quê. Copie uma seção existente e mude só o texto, que dá certo.

---

## Passo 3: escolha quem escreve o jornal (a IA)

### Caminho A: chave da API (recomendado: tudo automático)

1. Crie uma conta na plataforma da Anthropic: [platform.claude.com](https://platform.claude.com).
2. Em **Billing**, coloque créditos (dá para começar com US$ 5) e, se quiser, defina um
   limite de gasto mensal.
3. Em **API keys**, clique em **Create key**, dê um nome (ex.: "jornal") e **copie a chave**
   (ela começa com `sk-ant-` e só aparece uma vez).
4. No seu repositório do GitHub: **Settings > Secrets and variables > Actions > New repository
   secret**. Nome: `ANTHROPIC_API_KEY`. Valor: a chave. **Add secret**.

Pronto: todo dia, no horário marcado, o próprio GitHub chama a IA, salva a edição e entrega.

> A chave é como uma senha com cartão de crédito: **nunca** coloque num arquivo do
> repositório nem mande por mensagem. Só nos *Secrets*.

### Caminho B: tarefa agendada com a sua assinatura do Claude

1. Conecte o GitHub ao Claude em [claude.ai/code](https://claude.ai/code), se ainda não fez.
2. Abra [claude.ai/code/routines](https://claude.ai/code/routines) e clique em **New task**
   (ou **New**, e depois **Set up manually**, se aparecer).
3. Preencha:
   - **Nome**: "Meu jornal".
   - **Instruções**: copie o texto de [`rotina/prompt-rotina.md`](rotina/prompt-rotina.md),
     trocando o nome do repositório pelo seu.
   - **Trigger > Schedule**: diário, no horário em que quer o jornal (uns 20 minutos antes de
     quando quer ler; o horário aqui é o seu horário local).
   - **Repository**: o seu repositório do jornal.
   - **Cloud environment**: o ambiente padrão tem a rede limitada e pode bloquear os sites de
     notícia. Edite o ambiente e escolha **Network access: Full** (ou adicione os domínios
     dos seus feeds em **Allowed domains**). Mesmo bloqueado, a IA consegue ler os sites com a
     ferramenta de busca dela, só que com mais esforço.
   - **Modelo**: o que preferir (o Opus escreve melhor; o Sonnet gasta menos do seu limite).
4. Clique em **Create** e depois em **Run now** para testar.

Quando a tarefa salva a edição no repositório, a automação do GitHub monta e entrega
sozinha. Neste caminho você **não** precisa da `ANTHROPIC_API_KEY`.

---

## Passo 4: o e-mail que faz as entregas

O jornal é entregue por um Gmail (pode ser o seu). O Gmail não aceita a senha normal para
envios automáticos; ele usa uma **senha de app**:

1. A **verificação em duas etapas** precisa estar ativa na conta Google
   (Conta Google > Segurança).
2. Abra [myaccount.google.com/apppasswords](https://myaccount.google.com/apppasswords).
3. Crie uma senha com o nome "Jornal" e copie os 16 caracteres.
4. No GitHub (**Settings > Secrets and variables > Actions**), crie dois segredos:

| Nome | Valor |
|---|---|
| `GMAIL_USUARIO` | o endereço do Gmail que vai enviar |
| `GMAIL_SENHA_APP` | a senha de app de 16 caracteres |

> Usa Outlook ou outro e-mail? Crie também o segredo `SMTP_SERVIDOR` com o servidor e a
> porta (ex.: `smtp.office365.com:587`) e use o seu e-mail e senha de app nos dois acima.

---

## Passo 5: escolha onde quer receber

Pode ligar mais de um no `entrega` do `meu-jornal.yaml`.

### No Kindle (EPUB com capa e sumário)

1. Descubra o endereço **Send to Kindle** do seu aparelho: na Amazon, **Conta > Conteúdo e
   dispositivos > Dispositivos >** (seu Kindle) **> E-mail**. Termina em `@kindle.com`.
   O **app Kindle do celular** também tem um endereço desses: assim o jornal chega no
   celular, com a mesma capa.
2. Autorize o Gmail do Passo 4: **Conta > Conteúdo e dispositivos > Preferências >
   Configurações de documentos pessoais > Lista de e-mails de documentos pessoais aprovados >
   Adicionar novo endereço de e-mail aprovado**. Sem isso, a Amazon descarta o envio.
3. Crie o segredo `KINDLE_EMAIL` com o endereço `@kindle.com`.
4. No `meu-jornal.yaml`: `kindle: true`.

O jornal aparece na biblioteca do Kindle como documento, ao lado dos livros. Ao abrir,
toque em "Ir para" para ver o sumário por seção.

### No e-mail (para ler no celular)

1. Crie o segredo `EMAIL_DESTINO` com o endereço que vai receber. Mais de um? Separe por
   vírgula: `eu@gmail.com, mae@gmail.com`.
2. No `meu-jornal.yaml`: `email: true`. Com `epub_no_email: true`, o EPUB vai junto, em
   anexo, para abrir no Apple Livros, no Google Play Livros ou noutro leitor.

O jornal chega no corpo do e-mail, numa coluna que cabe bem na tela do celular, com o
cabeçalho do jornal, a manchete, o sumário e todas as seções.

### No site (todas as edições numa página)

1. O repositório precisa ser **público** (ou de um plano pago do GitHub).
2. No GitHub: **Settings > Pages > Build and deployment > Source: GitHub Actions**.
3. No `meu-jornal.yaml`: `site: true`.

Depois da próxima execução, o endereço aparece em **Settings > Pages** (algo como
`https://seu-usuario.github.io/meu-jornal/`). Salve nos favoritos do celular ou use
**Adicionar à tela de início** para ter um ícone do jornal.

---

## Passo 6: o primeiro jornal

1. Abra a aba **Actions** do seu repositório e clique em **Jornal do dia** à esquerda.
2. Clique em **Run workflow** (à direita), deixe os campos como estão e confirme.
3. Em uns 3 a 6 minutos a bolinha fica verde ✅. Clique na execução para ver:
   - os passos (se algo deu errado, o passo fica vermelho com a explicação);
   - em **Artifacts**, o arquivo `jornal` para baixar o EPUB e o HTML.
4. Confira o Kindle (pode levar alguns minutos para chegar), o e-mail e/ou o site.

No caminho B, rode a tarefa com **Run now** em claude.ai/code/routines: quando ela salvar a
edição, a execução do GitHub começa sozinha.

> **Testar só a configuração**: se o `meu-jornal.yaml` tiver um erro, o passo "Conferir a
> configuração" fica vermelho e diz o que arrumar (por exemplo, "a seção nº 3 está sem
> 'titulo'").

---

## Passo 7: o horário da entrega

**Caminho A:** o horário está no arquivo `.github/workflows/jornal.yml`, na linha
`cron: "0 9 * * *"`. Ele é em **UTC** (3 horas a mais que Brasília):

| Quero o jornal às (Brasília) | Escreva |
|---|---|
| 5h | `cron: "0 8 * * *"` |
| 6h | `cron: "0 9 * * *"` |
| 7h | `cron: "0 10 * * *"` |
| 6h30 | `cron: "30 9 * * *"` |

O GitHub às vezes atrasa o início em alguns minutos (em dias cheios, mais). Se quiser ler às
6h em ponto, marque para as 5h.

**Caminho B:** o horário é o da tarefa agendada, no seu horário local.

---

## Visual e ilustrações

O jornal sai, por padrão, com um visual limpo de jornal clássico: o nome em letra serifada,
filetes, sumário na capa e uma linha fina entre as matérias. Você pode mudar as fontes e
colocar as suas próprias ilustrações.

### Fontes

No `meu-jornal.yaml`, em `visual`:

```yaml
visual:
  fonte_do_nome: "gotica"      # classica, gotica (de jornal antigo) ou cursiva
  fonte_das_secoes: "cursiva"  # classica, gotica ou cursiva
```

### Ilustrações

Todas são opcionais. Para usar:

1. **Escolha as imagens.** Para não ter problema de direitos autorais, use imagens em
   domínio público ou com licença livre. Bons lugares:
   - [Wikimedia Commons](https://commons.wikimedia.org) (procure, por exemplo, "vignette",
     "fleuron", "engraving", "woodcut" ou o tema que quiser; a página de cada arquivo diz a licença);
   - [Old Book Illustrations](https://www.oldbookillustrations.com) (gravuras de livros antigos);
   - [The Met Open Access](https://www.metmuseum.org/art/collection/search?showOnly=openAccess) e
     [Art Institute of Chicago](https://www.artic.edu/collection?is_public_domain=1) (filtrando por domínio público);
   - ou desenhos seus.
2. **Prepare.** Funcionam melhor desenhos e gravuras em **PNG com fundo transparente**
   (ou sobre fundo branco liso, que o jornal deixa transparente sozinho), com uns 400 a
   1000 pixels de lado. No Kindle tudo vira tons de cinza, então imagens com bom contraste
   ficam mais bonitas. Para tirar o fundo de uma imagem, sites como
   [remove.bg](https://www.remove.bg) ajudam.
3. **Envie para a pasta `ilustracoes/`** do seu repositório: abra a pasta no GitHub e use
   **Add file > Upload files**. Use nomes simples, sem espaço nem acento (ex.: `passaro.png`).
4. **Diga onde cada uma entra**, no `meu-jornal.yaml`:

```yaml
visual:
  ilustracoes:
    cabecalho: "ilustracoes/passaro.png"   # dos dois lados do nome (a da direita sai espelhada)
    capa: "ilustracoes/paisagem.png"       # grande, na capa, abaixo da manchete
    divisoria: "ilustracoes/ramo.png"      # entre as matérias, no lugar da linha fina
    fim: "ilustracoes/estrela.png"         # no fim da edição

secoes:
  - titulo: Tecnologia
    ilustracao: "ilustracoes/engrenagem.png"   # no topo dessa seção
```

Deixe `""` (vazio) onde não quiser imagem. Se o caminho estiver errado, o passo "Conferir a
configuração" avisa qual arquivo não achou.

> Dica: para o cabeçalho, uma figura virada para a direita fica bonita, porque a cópia
> espelhada do outro lado fica virada para o nome. Para a divisória, uma imagem bem mais
> larga que alta (um ramo, uma faixa de ornamento) funciona melhor.

As ilustrações do cabeçalho aparecem no Kindle, no e-mail e no site; as da capa, das seções,
da divisória e do fim aparecem no Kindle.

---

## Depois: ajustes e ideias

- **Mudar o jornal**: edite o `meu-jornal.yaml` a qualquer hora. A próxima edição já sai
  diferente. Dica: depois de uma semana, releia as edições e afine o `o_que_entra` das
  seções ("menos notícias de lançamento de celular", "mais receitas vegetarianas").
- **Pedir para a IA mudar por você**: abra o seu repositório no
  [Claude Code](https://claude.ai/code) e peça em português ("acrescente uma seção de
  xadrez aos domingos", "deixe o e-mail com letra maior").
- **Gastar menos** (caminho A): troque o modelo por `claude-sonnet-5-6`, diminua o
  `max_pesquisas` ou desligue `pesquisar_na_web`.
- **Cores e espaçamentos**: os do e-mail e do site estão em `estilo/web.css`; os do Kindle,
  em `estilo/jornal.css`.

Algumas ideias de seções, para inspirar:

- **Agenda da sua cidade**: shows, exposições, teatro e feiras (coloque os sites dos lugares
  em `sites` e peça um quadro "Em cartaz").
- **Neste dia na história**, **Uma palavra em outra língua**, **Uma receita da estação**,
  **Dica de produtividade**, **Um poema**, **Curiosidade de ciência**.
- **Folhetim**: um livro em domínio público contado em capítulos, um por dia, como nos
  jornais antigos.
- **Desafio do dia**: uma charada, uma palavra cruzada pequena ou um problema de xadrez (o
  EPUB desenha o tabuleiro; veja `guia/FORMATO.md`).
- **Esporte do seu time**, **Clima da semana**, **Lançamentos de livros**.

---

## Quando algo dá errado

| O que aconteceu | O que fazer |
|---|---|
| O passo "Conferir a configuração" ficou vermelho | Leia a mensagem: ela diz a linha ou a seção com problema. Quase sempre é espaço a mais/a menos ou dois-pontos sem aspas. |
| "Sem o segredo ANTHROPIC_API_KEY" | Caminho A: crie o segredo (Passo 3). Caminho B: é normal, ignore. |
| Erro de crédito/billing da API | Coloque créditos na plataforma da Anthropic. |
| "O e-mail recusou o login" | A `GMAIL_SENHA_APP` precisa ser a senha de app de 16 letras, não a senha normal. Confira também a verificação em duas etapas. |
| Execução verde, mas nada no Kindle | Confira se o Gmail está na lista de e-mails aprovados da Amazon (Passo 5) e se o `KINDLE_EMAIL` está certo. A entrega pode levar até uns 10 minutos. |
| "falta o segredo KINDLE_EMAIL / EMAIL_DESTINO" | Crie o segredo ou desligue essa entrega no `meu-jornal.yaml`. |
| Um feed não abriu | Aparece como aviso amarelo; o jornal sai do mesmo jeito. Confira o endereço ou troque o feed. |
| O jornal não saiu num dia | Veja a aba Actions. Para mandar de novo: **Run workflow** com a data. |
| Repetiu um assunto de ontem | A IA lê os títulos dos últimos 7 dias; deixe a regra mais clara no `o_que_entra`. |
| O site não aparece | Settings > Pages > Source precisa estar em **GitHub Actions**, e o repositório, público. |
| Parou de rodar depois de muito tempo | O GitHub pausa agendamentos de repositórios sem atividade por 60 dias. Como o jornal salva uma edição por dia, isso não costuma acontecer; se acontecer, a aba Actions mostra um botão para reativar. |

---

## O que tem em cada pasta

| Arquivo ou pasta | O que é |
|---|---|
| `meu-jornal.yaml` | **A sua configuração** (o único arquivo que você precisa mudar) |
| `edicoes/` | Todas as edições, uma por dia (`AAAA-MM-DD.md`) |
| `exemplos/` | Uma edição de exemplo |
| `prompts/regras.md` | As regras gerais que a IA segue (fontes, imagens, formato) |
| `rotina/prompt-rotina.md` | O texto da tarefa agendada (caminho B) |
| `guia/FORMATO.md` | O formato de uma edição, para quem quiser escrever à mão |
| `scripts/` | Os programas: ler feeds, escrever com a IA, montar o EPUB e o e-mail, enviar |
| `estilo/` | O visual (Kindle e e-mail/site) |
| `ilustracoes/` | As suas ilustrações (opcional) |
| `fontes/` | As fontes do jornal, todas de licença livre |
| `.github/workflows/jornal.yml` | A automação diária do GitHub |

## Créditos

Fontes Old Standard, UnifrakturMaguntia e Pinyon Script, sob a SIL Open Font License (ver
`fontes/`).

Projeto criado por [Bru Z.](https://github.com/bru-z), para uso não comercial (ver [`LICENSE`](LICENSE)).
