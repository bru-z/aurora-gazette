# Tutorial: monte o seu jornal pessoal feito com IA

*English version: [TUTORIAL.en.md](TUTORIAL.en.md)*

<img src="exemplos/tutorial/tutorial.webp" width="100%" alt="Tutorial. Do zero ao seu primeiro jornal em sete passos, sem precisar programar: copie, conte do que gosta, escolha a IA, prepare o envio, escolha onde ler, rode o primeiro e marque a hora. Sete janelas mostram o céu da noite até o sol já alto.">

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
10. [Depois: ajustes e ideias](#depois-ajustes-e-ideias)
11. [Quando algo dá errado](#quando-algo-dá-errado)

---

## 1. Como funciona

<img src="exemplos/como-funciona.svg" width="100%" alt="Seus feeds RSS e o arquivo meu-jornal.yaml vão para o Claude, que escolhe, confere e resume as notícias. A edição do dia vai para o GitHub Actions, que monta e entrega no Kindle, no e-mail e no site.">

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
| **Claude**, com assinatura paga ou chave da API ([usa outra IA?](#qual-ia-eu-posso-usar)) | A IA que escreve | Veja abaixo |
| Kindle ou app Kindle (opcional) | Ler no Kindle | — |

### Qual IA eu posso usar?

O jornal foi feito para o **Claude**. Veja o seu caso antes de começar:

| O que você tem | Funciona? | Como fica |
|---|---|---|
| **Assinatura paga do Claude** | ✅ Pronto | Sozinho, todo dia ([caminho B](#caminho-b-tarefa-agendada-com-a-sua-assinatura-do-claude)) |
| **Chave da API do Claude** | ✅ Pronto | Sozinho, todo dia ([caminho A](#caminho-a-chave-da-api-recomendado-tudo-automático)) |
| **ChatGPT, Gemini, Grok** ou outra IA de conversa | ⚠️ Com adaptação | Você cola a edição à mão, ou tenta uma tarefa agendada dela ([caminho C](#caminho-c-outra-ia-chatgpt-gemini-grok)) |
| **Chave da API** da OpenAI, do Google, da xAI ou de outra empresa | ❌ Ainda não | O programa só conversa com a API do Claude |

Só a **escrita** depende da IA. Montar a capa e entregar no Kindle, no e-mail e no site funciona igual
com qualquer uma: basta a edição chegar na pasta `edicoes/`.

> **Assinatura e chave da API são coisas diferentes.** Pagar o plano mensal de um chat não costuma dar uma
> chave da API: ela é criada em outro site e cobrada à parte, pelo uso.

### Quanto custa a IA?

Com o Claude, há dois caminhos:

- **Caminho A, chave da API do Claude** (o mais automático): você paga pelo uso, com créditos
  pré-pagos na plataforma da Anthropic. Uma edição de uns 15 minutos de leitura custa, em
  média, **algo entre US$ 0,20 e US$ 0,60 com o modelo `claude-opus-5-6`** (o padrão), ou
  mais ou menos a metade com o `claude-sonnet-5-6`. Isso dá por volta de US$ 6 a 18 por mês
  com o Opus. São estimativas: o valor real depende do tamanho do jornal, de quantos feeds
  você usa e de quantas buscas na web a IA faz. Os créditos são pré-pagos: com a recarga
  automática desligada, você nunca gasta mais do que colocou.
- **Caminho B, assinatura do Claude** (Pro, Max, Team ou Enterprise): se você já assina, uma
  *tarefa agendada* do Claude Code escreve o jornal todo dia, sem custo extra além da
  assinatura (as execuções contam no limite de uso do seu plano).

GitHub e Gmail são gratuitos para esse uso.

---

## Passo 1: crie a sua cópia do jornal

<img src="exemplos/tutorial/passo-1.webp" width="100%" alt="A página do Aurora Gazette no GitHub, com o botão Use this template. Na frente, a janela Create a new repository, com o nome meu-jornal e a opção Private marcada como recomendada.">

1. Entre no GitHub (crie a conta se ainda não tiver).
2. Abra o [repositório modelo](https://github.com/bru-z/aurora-gazette) e clique no botão verde **Use this template > Create a new repository**.
3. Dê um nome (ex.: `meu-jornal`) e escolha:
   - **Private** (privado, o mais indicado): os seus interesses e edições não ficam abertos na
     internet. Só os serviços que montam o jornal (GitHub, a IA e o seu e-mail) leem o que
     precisam. Dá para usar Kindle e e-mail normalmente. O site (GitHub Pages) num repositório
     privado só funciona em planos pagos do GitHub.
   - **Public** (público): qualquer pessoa com o link pode ver os arquivos e as edições. Use
     se quiser o site gratuito.
4. Clique em **Create repository**. Pronto: a partir daqui, tudo acontece na **sua** cópia.

> O modelo funciona em português e em inglês. O arquivo `my-newspaper.yaml` é a configuração
> em inglês: pode ignorar ou apagar. Enquanto o `meu-jornal.yaml` existir, vale ele.

> Sem o botão "Use this template"? Use **Fork** (canto superior direito). Num fork, a automação
> vem desligada, e são dois passos para ligar: abra a aba **Actions** e clique em **I understand
> my workflows, go ahead and enable them**; depois clique em **Jornal do dia**, à esquerda, e em
> **Enable workflow**. Sem o segundo passo, o jornal não sai no horário marcado.

---

## Passo 2: conte ao jornal quem você é

<img src="exemplos/tutorial/passo-2.webp" width="100%" alt="No arquivo meu-jornal.yaml, o nome Ana, as ferramentas de IA, as receitas práticas e o futebol estão destacados: é o que você troca. Ao lado, a primeira página que sai disso, A Gazeta da Manhã.">

É aqui que o jornal vira **seu**. Os textos que vêm no arquivo são só um exemplo: troque pelos
seus interesses.

No seu repositório, clique no arquivo **`meu-jornal.yaml`** e depois no **lápis** (✏️,
"Edit this file"). Mude o que quiser e, no fim, clique em **Commit changes**.

O arquivo é todo comentado. Para começar, três partes bastam:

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

### `leitor`: quem você é e do que gosta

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
```

### `secoes`: as seções do jornal

Cada seção tem um título, uma explicação do que entra nela e, se quiser, os sites de onde vêm
as notícias. Apague as que não combinam com você e crie as suas:

```yaml
secoes:
  - titulo: Na cozinha
    dias: [sab, dom]          # opcional: só no fim de semana
    o_que_entra: >
      Uma receita prática com ingredientes da estação, com ingredientes e modo de preparo.
    feeds:                    # opcional: de onde vêm as notícias
      - https://site-de-receitas.com/feed/
```

### E o resto?

Para o primeiro jornal, isso basta. Mas dá para mudar muito mais: as **imagens** (as fixas, que
você escolhe, e as que a IA procura para cada matéria), as **letras**, o tom, o tamanho, a frase
da capa e onde achar os feeds.

**👉 O [PERSONALIZAR.md](PERSONALIZAR.md) mostra tudo, com exemplos.** Ele também tem três modelos
prontos para copiar e um pedido para a IA preencher o arquivo por você, conversando.

> **Cuidado com os espaços.** O YAML usa os espaços do começo da linha para saber o que está
> dentro do quê. Copie uma seção existente e mude só o texto, que dá certo.

---

## Passo 3: escolha quem escreve o jornal (a IA)

<img src="exemplos/tutorial/passo-3.webp" width="100%" alt="Três caminhos. A: chave da API do Claude, sozinho, todo dia. B: tarefa agendada na assinatura do Claude, sozinho, todo dia. C: outra IA, como ChatGPT, Gemini ou Grok, em que você cola a edição.">

Escolha **um** caminho. O A e o B são para o Claude; o C é para quem usa outra IA.

### Caminho A: chave da API (recomendado: tudo automático)

1. Crie uma conta na plataforma da Anthropic, a empresa que faz o Claude: [platform.claude.com](https://platform.claude.com).
2. Em **Billing**, coloque créditos (dá para começar com US$ 5). Deixe a recarga automática
   (**auto-reload**) **desligada** e defina um limite de gasto mensal: assim, mesmo que algo dê
   errado, o gasto para ali.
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
   - **Repository**: o seu repositório do jornal. Se não achar este campo ou o próximo, abra
     **Advanced settings**.
   - **Cloud environment**: o ambiente padrão tem a rede limitada e pode bloquear os sites de
     notícia. Edite o ambiente, deixe **Network access** em **Limited**, com **Allow package
     managers** marcado, e escreva em **Allowed domains** os sites que estão em `feeds` e `sites`
     no seu `meu-jornal.yaml`, um por linha (só o começo do endereço, como `tecnoblog.net`).
     Depois da primeira execução, a lista pronta aparece no GitHub, em **Actions**, no passo
     "Conferir a configuração". Mesmo com um site bloqueado, a IA consegue ler com a ferramenta
     de busca dela, só que com mais esforço.
   - **Modelo**: o que preferir (o Opus escreve melhor; o Sonnet gasta menos do seu limite).
4. Clique em **Create**. O botão **Run now**, que roda na hora, fica para o [Passo 6](#passo-6-o-primeiro-jornal):
   antes, configure o envio nos Passos 4 e 5.

> Existe também a opção **Full**, que libera a internet inteira. É mais prática, mas menos segura: a
> tarefa lê páginas de fora e pode mudar o seu repositório. Prefira a lista de sites.

Quando a tarefa salva a edição no repositório, a automação do GitHub monta e entrega
sozinha. Neste caminho você **não** precisa da `ANTHROPIC_API_KEY`.

### Caminho C: outra IA (ChatGPT, Gemini, Grok...)

> **Atenção:** este caminho não vem pronto. O jeito 1 funcionou num teste curto com o **Grok** e o **Gemini**
> (dezembro de 2026), mas você repete os passos em cada edição. O ChatGPT e o jeito 2 ainda não foram testados.

**Jeito 1: à mão, com qualquer chat que pesquise na web**

Faça os Passos 4 e 5 antes de salvar a primeira edição, porque é ao salvar que ela é enviada.

1. Abra um chat novo, com a pesquisa na web ligada, e cole este pedido:

   ```text
   Escreva a edição de hoje do meu jornal pessoal. Embaixo deste pedido estão dois arquivos:
   - meu-jornal.yaml: quem eu sou, do que gosto e as seções.
     Faça só as seções de hoje (veja "dias").
   - FORMATO.md: o formato do arquivo. Siga exatamente.

   Pesquise na web as notícias das últimas 24 a 48 horas,
   começando pelos feeds e sites de cada seção.
   Abra cada link antes de citar. Não invente fato, número, data
   nem citação: se não confirmou, deixe de fora.
   Cada matéria tem de 2 a 4 frases e termina com o link da fonte.
   Imagens: só em domínio público ou com licença livre. Abra a página de cada
   uma, confira a licença e ponha no crédito o autor, a licença e o link.
   Se não deu para confirmar, deixe sem imagem.
   As chamadas da capa falam só de matérias que estão nesta edição.
   Só ponha frase_do_dia se o meu-jornal.yaml pedir.

   Responda só com o conteúdo do arquivo, dentro de um bloco de código,
   começando pela linha ---
   ```

2. Embaixo do pedido, cole o conteúdo do seu `meu-jornal.yaml` e o do [`guia/FORMATO.md`](guia/FORMATO.md).
3. Leia a resposta e copie o que está dentro do bloco de código. Confira os links e se as chamadas da capa
   têm matéria lá dentro: a IA às vezes erra nisso.
4. No seu repositório, abra a pasta **`edicoes`** e clique em **Add file > Create new file**. O nome é a data
   de hoje no formato `AAAA-MM-DD.md`: para 4 de janeiro de 2027, seria `2027-01-04.md`. Cole a edição e clique
   em **Commit changes**.

O GitHub percebe a edição nova, confere se ela está completa, monta e entrega sozinho.

**Jeito 2: automático, se a sua IA tiver tarefas agendadas**

Use o texto de [`rotina/prompt-rotina.md`](rotina/prompt-rotina.md) numa tarefa diária da sua IA. Para dar
certo, ela precisa conseguir:

- abrir o seu repositório no GitHub e **salvar um arquivo direto no branch `main`**, sem pull request;
- pesquisar e abrir páginas na web;
- rodar comandos (Python). Se não rodar, cole nela o pedido do jeito 1;
- funcionar no horário marcado. Algumas só rodam com o computador ligado.

**E com a chave da API de outra empresa?** Ainda não dá: seria preciso mudar o arquivo
`scripts/escrever_edicao.py`.

Neste caminho você também **não** precisa da `ANTHROPIC_API_KEY`.

---

## Passo 4: o e-mail que faz as entregas

<img src="exemplos/tutorial/passo-4.webp" width="100%" alt="A senha de app de 16 letras, criada na conta Google com o nome Jornal, vai para os segredos do GitHub, em Actions secrets: GMAIL_USUARIO e GMAIL_SENHA_APP, com os valores escondidos.">

O jornal é entregue por um Gmail (pode ser o seu). O Gmail não aceita a senha normal para
envios automáticos; ele usa uma **senha de app**.

> **A senha de app não existe em todas as contas.** Ela pode não aparecer em conta de trabalho ou de escola,
> com Proteção Avançada ou com a verificação em duas etapas só por chave de segurança. Se for o seu caso, crie
> um Gmail comum só para enviar o jornal: você continua recebendo no endereço que quiser.

1. A **verificação em duas etapas** precisa estar ativa na conta Google
   (Conta Google > Segurança).
2. Abra [myaccount.google.com/apppasswords](https://myaccount.google.com/apppasswords).
3. Crie uma senha com o nome "Jornal" e copie os 16 caracteres.
4. No GitHub (**Settings > Secrets and variables > Actions**), crie dois segredos:

| Nome | Valor |
|---|---|
| `GMAIL_USUARIO` | o endereço do Gmail que vai enviar |
| `GMAIL_SENHA_APP` | a senha de app de 16 caracteres |

> **Não usa Gmail?** O iCloud também funciona: crie uma *senha específica de app* na sua conta da Apple, use o
> seu e-mail e essa senha nos dois segredos acima e crie mais um, `SMTP_SERVIDOR`, com `smtp.mail.me.com:587`.
> **Outlook e Hotmail não funcionam para enviar**: a Microsoft não aceita mais senha nesse tipo de envio. Para
> receber, pode ser qualquer e-mail.

---

## Passo 5: escolha onde quer receber

<img src="exemplos/tutorial/passo-5.webp" width="100%" alt="O mesmo jornal num Kindle, num celular e numa página da web. Embaixo de cada um, a chave que liga ou desliga: kindle true, email true e site false.">

Pode ligar mais de um no `entrega` do `meu-jornal.yaml`. O Kindle e o e-mail já vêm ligados:
**desligue (`false`) o que não for usar**, senão a execução fica vermelha pedindo o segredo que falta.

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
   vírgula: `eu@gmail.com, mae@gmail.com`. Cada pessoa recebe o seu, sem ver o endereço das outras.
2. No `meu-jornal.yaml`: `email: true`. Com `epub_no_email: true`, o EPUB vai junto, em
   anexo, para abrir no Apple Livros, no Google Play Livros ou noutro leitor.

O jornal chega no corpo do e-mail, numa coluna que cabe bem na tela do celular, com o
cabeçalho do jornal, a manchete, o sumário e todas as seções. A capa ilustrada, as gravuras das
seções e a letra escolhida para os títulos ficam para o Kindle e para o EPUB em anexo.

### No site (todas as edições numa página)

1. O repositório precisa ser **público** (ou de um plano pago do GitHub).
2. No GitHub: **Settings > Pages > Build and deployment > Source: GitHub Actions**.
3. No `meu-jornal.yaml`: `site: true`.

Depois da próxima execução, o endereço aparece em **Settings > Pages** (algo como
`https://seu-usuario.github.io/meu-jornal/`). Salve nos favoritos do celular ou use
**Adicionar à tela de início** para ter um ícone do jornal.

---

## Passo 6: o primeiro jornal

<img src="exemplos/tutorial/passo-6.webp" width="100%" alt="A aba Actions com o Jornal do dia e o botão Run workflow. Os cinco passos estão certos: conferir a configuração, escrever a edição com a IA, montar o EPUB e o e-mail, enviar ao Kindle e enviar por e-mail. Ao lado, o jornal no Kindle.">

**No caminho A:**

1. Abra a aba **Actions** do seu repositório e clique em **Jornal do dia** à esquerda.
2. Clique em **Run workflow** (à direita), deixe os campos como estão e confirme.
3. Em uns 3 a 6 minutos a bolinha fica verde ✅ se tudo foi escrito e enviado, ou vermelha ❌ se faltou
   alguma coisa. Clique na execução para ver:
   - os passos (o que deu errado fica vermelho, com a explicação);
   - em **Artifacts**, o arquivo `jornal` para baixar o EPUB e o HTML.
4. Confira o Kindle (pode levar alguns minutos para chegar), o e-mail e/ou o site.

**No caminho B**, rode a tarefa com **Run now** em claude.ai/code/routines: quando ela salvar a
edição, a execução do GitHub começa sozinha. **No caminho C**, ela começa quando você salva a edição na
pasta `edicoes`. O **Run workflow** só serve depois, para mandar de novo uma edição que já existe.

> **Testar só a configuração**: se o `meu-jornal.yaml` tiver um erro, o passo "Conferir a
> configuração" fica vermelho e diz o que arrumar (por exemplo, "a seção nº 3 está sem
> 'titulo'").

---

## Passo 7: o horário da entrega

<img src="exemplos/tutorial/passo-7.webp" width="100%" alt="No arquivo jornal.yml, a linha cron 0 9 * * *. Dois relógios mostram que 9h em UTC são 6h em Brasília. O sol já está alto.">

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

**Caminho C:** o jornal sai quando a edição é salva na pasta `edicoes`.

---

## Depois: ajustes e ideias

- **Mudar o jornal**: edite o `meu-jornal.yaml` a qualquer hora. A próxima edição já sai
  diferente. Dica: depois de uma semana, releia as edições e afine o `o_que_entra` das
  seções ("menos notícias de lançamento de celular", "mais receitas vegetarianas").
- **Refazer a edição de hoje**: se ela já existe, a IA não escreve outra. Apague o arquivo do dia na pasta
  `edicoes` (abra o arquivo, menu **⋯ > Delete file**) e rode de novo, como no Passo 6.
- **Pedir para a IA mudar por você**: abra o seu repositório no
  [Claude Code](https://claude.ai/code) e peça em português ("acrescente uma seção de
  xadrez aos domingos", "deixe o e-mail com letra maior").
- **Gastar menos** (caminho A): troque o modelo por `claude-sonnet-5-6`, diminua o
  `max_pesquisas` ou desligue `pesquisar_na_web`.
- **Cores e espaçamentos**: os do e-mail e do site estão em `estilo/web.css`; os do Kindle,
  em `estilo/jornal.css`.

**Quer mudar mais coisas?** Imagens, letras, seções novas e modelos prontos estão no
[PERSONALIZAR.md](PERSONALIZAR.md).

---

## Quando algo dá errado

| O que aconteceu | O que fazer |
|---|---|
| O passo "Conferir a configuração" ficou vermelho | Leia a mensagem: ela diz a linha ou a seção com problema. Quase sempre é espaço a mais/a menos ou dois-pontos sem aspas. |
| "Sem o segredo ANTHROPIC_API_KEY" | Caminho A: crie o segredo (Passo 3). Caminhos B e C: é normal, ignore. |
| "Não existe a edição de..." | Você pediu uma data que ainda não foi escrita, e nada foi enviado. Escreva essa edição primeiro, ou preencha no **Run workflow** a data de uma que já existe. |
| "o texto parece cortado no fim", "não há nenhuma matéria" | A edição chegou pela metade e não foi enviada. Caminho C: copie a resposta da IA de novo, até o fim. Caminhos A e B: rode de novo. |
| "A edição ficou grande demais" | Diminua o `tempo_de_leitura` ou o número de seções no `meu-jornal.yaml`. |
| "não é um modelo do Claude" | O campo `modelo` só aceita modelos do Claude. Para usar outra IA, siga o caminho C (Passo 3). |
| "falta o cabeçalho YAML" (caminho C) | A edição precisa começar pela linha `---`. Apague o que a IA escreveu antes dela, como ` ``` ` ou "Aqui está", e o ` ``` ` que sobrar no fim. |
| Erro de crédito/billing da API | Coloque créditos na plataforma da Anthropic. |
| "O e-mail recusou o login" | A `GMAIL_SENHA_APP` precisa ser a senha de app de 16 letras, não a senha normal. Confira também a verificação em duas etapas. |
| Execução verde, mas nada no Kindle | Confira se o Gmail está na lista de e-mails aprovados da Amazon (Passo 5) e se o `KINDLE_EMAIL` está certo. A entrega pode levar até uns 10 minutos. |
| "falta o segredo KINDLE_EMAIL / EMAIL_DESTINO" | A execução fica vermelha e essa entrega não sai. Crie o segredo ou desligue essa entrega no `meu-jornal.yaml`. |
| Não acho a "senha de app" no Google | Algumas contas não têm (veja o Passo 4). Crie um Gmail comum só para enviar. |
| Um feed não abriu ou "demorou demais" | Aparece como aviso amarelo; o jornal sai do mesmo jeito. Confira o endereço ou troque o feed. |
| O jornal não saiu num dia | Veja a aba Actions. Para mandar de novo uma edição: **Run workflow** com a data dela (`AAAA-MM-DD`). |
| Mudei a configuração, rodei de novo e veio o mesmo jornal | A edição de hoje já existia. Apague o arquivo dela na pasta `edicoes` e rode de novo. |
| Repetiu um assunto de ontem | A IA lê os títulos dos últimos 7 dias; deixe a regra mais clara no `o_que_entra`. |
| O site não aparece | Settings > Pages > Source precisa estar em **GitHub Actions**, e o repositório, público. |
| Parou de rodar depois de muito tempo | O GitHub pausa agendamentos de repositórios sem atividade por 60 dias. Como o jornal salva uma edição por dia, isso não costuma acontecer; se acontecer, a aba Actions mostra um botão para reativar. |

---

## O que tem em cada pasta

| Arquivo ou pasta | O que é |
|---|---|
| `meu-jornal.yaml` | **A sua configuração** (o único arquivo que você precisa mudar) |
| `PERSONALIZAR.md` | Tudo o que dá para mudar, com exemplos |
| `edicoes/` | Todas as edições, uma por dia (`AAAA-MM-DD.md`) |
| `exemplos/` | Uma edição de exemplo e, em `modelos/`, três configurações prontas |
| `prompts/regras.md` | As regras gerais que a IA segue (fontes, imagens, formato) |
| `rotina/prompt-rotina.md` | O texto da tarefa agendada (caminhos B e C) |
| `guia/FORMATO.md` | O formato de uma edição, para quem quiser escrever à mão |
| `scripts/` | Os programas: ler feeds, escrever com a IA, conferir, montar o EPUB e o e-mail, enviar |
| `estilo/` | O visual (Kindle e e-mail/site) |
| `ilustracoes/` | As imagens fixas do jornal: quatro gravuras de exemplo e as que você enviar |
| `fontes/` | As letras do jornal, todas de licença livre |
| `.github/workflows/jornal.yml` | A automação diária do GitHub |

## Créditos

Fontes Old Standard, UnifrakturMaguntia e Pinyon Script, sob a SIL Open Font License (ver
`fontes/`).

Projeto criado por [Bru Z.](https://github.com/bru-z), para uso não comercial (ver [`LICENSE`](LICENSE)).
