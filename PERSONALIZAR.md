# Deixe o jornal com a sua cara

*English version: [PERSONALIZE.en.md](PERSONALIZE.en.md)*

A Aurora Gazette é um modelo: **tudo o que aparece no jornal pode ser do seu jeito**. Os assuntos, as
seções, os sites de onde vêm as notícias, as imagens, as letras, o tom e até o que fica de fora. Você muda
um arquivo só, o `meu-jornal.yaml`, e a edição seguinte já sai diferente.

<img src="exemplos/tres-jornais.jpg" width="100%" alt="Três primeiras páginas feitas com o mesmo modelo. Caderno de Arte, com letra gótica e a gravura do Davi. Bytes &amp; Café, com letra clássica e sem imagem. Mesa Posta, com letra cursiva e a gravura de uma rosa.">

*Edições de exemplo, feitas com o mesmo modelo. O que muda é só a configuração.*

---

## Mapa: o que dá para mudar

| Quero mudar | Campo no `meu-jornal.yaml` | Exemplo |
|---|---|---|
| O nome, o lema e a cidade | `jornal` | `nome: "Mesa Posta"` |
| [Os assuntos de que eu gosto](#1-seus-interesses) | `leitor` > `sobre` e `gosta_de` | `- plantas e jardim` |
| [O que não quero ver](#1-seus-interesses) | `leitor` > `evitar` e `noticias_pesadas` | `- futebol` |
| [As seções, e em que dias saem](#2-as-seções) | `secoes` | `dias: [sab, dom]` |
| [Os sites de onde vêm as notícias](#3-de-onde-vêm-as-notícias) | `feeds` e `sites`, em cada seção | `- https://tecnoblog.net/feed/` |
| [As imagens fixas do jornal](#imagens-fixas) | `visual` > `ilustracoes` e `ilustracao` | `capa: "ilustracoes/rosa.png"` |
| [As imagens de cada matéria](#imagens-das-matérias) | `visual` > `imagens_das_materias` | `"uma por seção, só pinturas"` |
| [As letras dos títulos](#5-as-letras) | `visual` > `fonte_do_nome` e `fonte_das_secoes` | `"cursiva"` |
| [O tom, o tamanho e a língua](#6-o-tom-o-tamanho-e-a-língua) | `leitor` e `jornal` | `tempo_de_leitura: "10 minutos"` |
| Uma frase na capa | `frase_do_dia` | `"um provérbio, com a origem"` |

**Como editar:** no seu repositório, clique em `meu-jornal.yaml`, depois no lápis (✏️), mude o que quiser e
clique em **Commit changes**.

**Não sabe por onde começar?** Use um [modelo pronto](#7-comece-de-um-modelo-pronto) ou
[peça para a IA preencher por você](#8-peça-para-a-ia-preencher-por-você).

---

## 1. Seus interesses

É a parte que mais muda o jornal. Escreva como se estivesse contando a um amigo jornalista o que você quer ler:

```yaml
leitor:
  nome: "Clara"
  sobre: >
    Clara dá aula de história, visita museus sempre que viaja e gosta de entender
    o que está vendo.
  gosta_de:
    - escultura clássica e pintura do Renascimento
    - exposições em museus do Brasil
  evitar:
    - leilões e preço de obras
    - política partidária
  noticias_pesadas: "Guerras e crimes ficam de fora."
```

Quanto mais específico, melhor:

| Em vez de | Escreva |
|---|---|
| `- música` | `- samba antigo e shows gratuitos em São Paulo` |
| `- tecnologia` | `- inteligência artificial que ajuda no trabalho` |
| `- esporte` | `- vôlei feminino e corrida de rua para iniciantes` |

Pode ser qualquer assunto: xadrez, astronomia, bordado, o seu time, os livros que está lendo, o vestibular.

## 2. As seções

Cada seção tem um título, uma explicação do que entra nela e, se quiser, os dias em que aparece. Apague as que
vieram, mude a ordem e crie as suas:

```yaml
secoes:
  - titulo: Receita do dia
    o_que_entra: >
      Uma receita com até 8 ingredientes, com medidas, tempo e modo de preparo.

  - titulo: Exposições
    dias: [qui, sex, sab]            # sem esta linha, sai todo dia
    o_que_entra: 2 a 4 exposições abertas em Curitiba, com local e datas.
```

O `o_que_entra` é um pedido para a IA. Diga **quantas** notícias, **de que tipo** e **como** quer que ela conte.

**Seção sem notícia também vale.** Algumas ideias:

- **Obra do dia**, **Um poema**, **Neste dia na história**, **Uma palavra em outra língua**
- **Receita da estação**, **O que plantar este mês**, **Dica de produtividade**
- **Agenda da sua cidade**: ponha os sites dos lugares em `sites` e peça o quadro "Em cartaz"
- **Folhetim**: um livro em domínio público contado em capítulos, um por dia
- **Desafio do dia**: uma charada ou um problema de xadrez (o EPUB desenha o tabuleiro; veja `guia/FORMATO.md`)

## 3. De onde vêm as notícias

Você escolhe os sites. Cada seção pode ter os seus:

```yaml
  - titulo: Tecnologia
    o_que_entra: 3 a 5 notícias, dizendo o que muda na prática.
    feeds:                                  # endereços de RSS
      - https://tecnoblog.net/feed/
    sites:                                  # páginas que a IA pode abrir para procurar
      - https://masp.org.br/exposicoes
```

**RSS** é um endereço que lista as notícias novas de um site. Para achar:

- Tente o endereço do site com `/feed` ou `/rss` no fim, como `https://tecnoblog.net/feed/`.
- Procure no site um ícone laranja ou um link "RSS".
- **Para qualquer assunto**, use o Google Notícias:
  `https://news.google.com/rss/search?q=SEU+ASSUNTO&hl=pt-BR&gl=BR&ceid=BR:pt-419`
  (troque `SEU+ASSUNTO` por `jardinagem`, por exemplo).
- Muitas newsletters também têm. As do Substack usam `https://nome.substack.com/feed`.

Alguns para começar:

| Assunto | Feed |
|---|---|
| Tecnologia | `https://tecnoblog.net/feed/` |
| Tecnologia e IA (inglês) | `https://www.technologyreview.com/feed/` |
| Economia e investimentos | `https://www.infomoney.com.br/feed/` |
| Mundo | `https://feeds.bbci.co.uk/portuguese/rss.xml` |
| Programação (inglês) | `https://stackoverflow.blog/feed/`, `https://hnrss.org/best` |

## 4. As imagens

O jornal pode ter dois tipos de imagem, juntos ou separados. E também fica bonito sem nenhuma.

<img src="exemplos/imagens-fixas-e-do-dia.jpg" width="100%" alt="Página da seção Obra do dia. A gravura pequena embaixo do título da seção é uma imagem fixa: você escolhe uma vez e ela aparece em toda edição. O busto do Davi com moldura é a imagem da matéria: muda todo dia, conforme o texto.">

### Imagens fixas

São as que **você escolhe** e que se repetem em toda edição, como a identidade do jornal.

1. **Escolha a imagem.** Pode ser um desenho ou uma foto sua, ou algo em domínio público. Bons lugares:
   - [Wikimedia Commons](https://commons.wikimedia.org): procure "engraving", "vignette" ou o tema que quiser,
     e veja a licença na página do arquivo;
   - [Old Book Illustrations](https://www.oldbookillustrations.com): gravuras de livros antigos;
   - [The Met](https://www.metmuseum.org/art/collection/search?showOnly=openAccess) e
     [Art Institute of Chicago](https://www.artic.edu/collection?is_public_domain=1), com o filtro de domínio público.
2. **Envie para a pasta `ilustracoes/`** do seu repositório, em **Add file > Upload files**. Use um nome simples,
   sem espaço nem acento, como `passaro.png`.
3. **Diga onde ela entra**, no `meu-jornal.yaml`:

```yaml
visual:
  ilustracoes:
    cabecalho: "ilustracoes/passaro.png"     # dos dois lados do nome do jornal
    capa: "ilustracoes/busto-davi.png"       # grande, na primeira página
    divisoria: "ilustracoes/friso-rosas.png" # entre as matérias
    fim: ""                                  # vazio: sem imagem

secoes:
  - titulo: Receita do dia
    ilustracao: "ilustracoes/rosa.png"       # no alto desta seção
```

| Lugar | Kindle | E-mail | Site |
|---|:-:|:-:|:-:|
| Cabeçalho | ✅ | ✅ | ✅ |
| Capa, seções, divisória e fim | ✅ | — | — |

Quatro gravuras já vêm na pasta, para você testar: `busto-davi.png`, `rosa.png`, `sol.png` e `friso-rosas.png`.

> **Para ficar bonito:** desenhos e gravuras em PNG com fundo transparente ou branco, com 400 a 1000 pixels de
> lado. No Kindle tudo vira tons de cinza, então prefira imagens com bom contraste. No cabeçalho, use uma figura
> virada para a direita: a cópia do outro lado sai espelhada, e as duas olham para o nome. Na divisória, prefira
> uma imagem bem mais larga que alta.

### Imagens das matérias

São as que **a IA procura a cada dia**, conforme o assunto: a pintura de que a matéria fala, o retrato antigo de
um escritor, a gravura de uma planta. Você diz o que prefere, com as suas palavras:

```yaml
visual:
  imagens_das_materias: "uma por seção, de preferência pinturas e gravuras antigas"
```

| Quero | Escreva |
|---|---|
| Muitas imagens | `"uma em cada matéria"` |
| Só de um tipo | `"só pinturas e esculturas"` ou `"só gravuras botânicas"` |
| Em algumas seções | `"só na seção Obra do dia"` |
| Só texto | `"nenhuma"` |

Também dá para pedir em uma seção, no `o_que_entra`: "sempre com a imagem da obra e o nome do museu".

- A IA usa **só imagens em domínio público ou com licença livre**: confere a licença na página da imagem e põe o
  crédito embaixo. Fotos de sites de notícia ficam de fora, por causa dos direitos autorais.
- No Kindle, elas saem em tons de cinza e as pinturas ganham moldura. No e-mail e no site, saem em cores.
- Se a imagem não abrir, a matéria sai sem ela no Kindle.

## 5. As letras

O nome do jornal e o título das seções podem ter três estilos:

```yaml
visual:
  fonte_do_nome: "gotica"        # classica, gotica (de jornal antigo) ou cursiva
  fonte_das_secoes: "classica"   # as mesmas opções
```

Na figura do alto desta página, o Caderno de Arte usa a `gotica`, o Bytes & Café usa a `classica` e o Mesa Posta
usa a `cursiva`. O texto das matérias segue a letra que você escolheu no seu Kindle.

| Letra | Kindle | E-mail | Site |
|---|:-:|:-:|:-:|
| Nome do jornal | ✅ | ✅ | ✅ |
| Título das seções | ✅ | — | ✅ |

No e-mail, o título das seções sai sempre na letra comum, porque quase nenhum aplicativo de e-mail mostra outras.

## 6. O tom, o tamanho e a língua

```yaml
leitor:
  tom: "carinhoso e tranquilo, como uma conversa na cozinha"
  tempo_de_leitura: "10 minutos"

jornal:
  idioma: "português do Brasil"
```

- **`tom`**: "direto e sem jargão", "bem-humorado", "como um jornal antigo".
- **`tempo_de_leitura`**: a IA ajusta quantas matérias entram e o tamanho delas.
- **`idioma`**: a língua em que o jornal é escrito, mesmo que as notícias venham em outra.

## 7. Comece de um modelo pronto

Abra o que mais parece com você, copie tudo para o seu `meu-jornal.yaml` e troque o que quiser:

| Modelo | Para quem gosta de | Imagens | Letra do nome |
|---|---|---|---|
| [`arte-e-historia.yaml`](exemplos/modelos/arte-e-historia.yaml) | Museus, história e livros | Uma em cada matéria | Gótica |
| [`tecnologia-e-carreira.yaml`](exemplos/modelos/tecnologia-e-carreira.yaml) | IA, programação e trabalho | Nenhuma | Clássica |
| [`casa-e-cozinha.yaml`](exemplos/modelos/casa-e-cozinha.yaml) | Receitas, jardim e boas notícias | Poucas, só gravuras | Cursiva |

## 8. Peça para a IA preencher por você

Se preferir conversar em vez de editar o arquivo, abra um chat com a IA que você usa (Claude, ChatGPT, Gemini, Grok...), cole este pedido e, embaixo dele, o
conteúdo do seu `meu-jornal.yaml`:

```
Quero personalizar o meu jornal pessoal. O arquivo de configuração está abaixo.

Faça uma pergunta de cada vez, até 8 no total, sobre: meus interesses, o que não quero ver,
as seções e os dias em que saem, de onde vêm as notícias, as imagens (fixas e das matérias),
as letras, o tom e o tempo de leitura.

Depois devolva o arquivo inteiro, pronto para colar. Não mude o nome dos campos nem os
espaços do começo das linhas. Só use endereços de RSS que você conferiu que existem.
```

Copie a resposta para o `meu-jornal.yaml` e salve.

---

## Depois de mudar

- A mudança vale a partir da próxima edição. Para ver já, apague a de hoje na pasta `edicoes`, se ela existir, e
  [rode o jornal de novo](TUTORIAL.md#passo-6-o-primeiro-jornal).
- Se houver um erro de digitação, o passo "Conferir a configuração", na aba **Actions**, fica vermelho e diz o que
  arrumar.
- Leia por uma semana e vá afinando: "menos lançamentos de celular", "mais receitas vegetarianas".
- Quer mudar cores, margens ou algo que não está aqui? Os estilos ficam em `estilo/`, e você pode pedir a mudança
  em português no [Claude Code](https://claude.ai/code).

Ainda não montou o seu? Comece pelo [TUTORIAL.md](TUTORIAL.md).
