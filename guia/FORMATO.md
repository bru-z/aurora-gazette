# Formato de uma edição

*In English: [FORMAT.en.md](FORMAT.en.md)*

Cada edição é um arquivo `edicoes/AAAA-MM-DD.md`. No caminho automático, a IA já
escreve nesse formato; este guia serve para outra IA ou para quem quiser escrever ou corrigir à mão. Veja
`exemplos/2027-01-04.md` como exemplo completo.

## Cabeçalho (obrigatório)

```yaml
---
data: 2027-01-04
manchete: Título da principal notícia do dia (até ~90 caracteres)
linha_fina: Uma frase que completa a manchete (opcional)
chamadas:            # até 3 chamadas curtas para a capa
  - Primeira chamada
  - Segunda chamada
  - Terceira chamada
frase_do_dia:        # opcional
  texto: A frase, sem aspas
  autor: Autor, obra
---
```

Se um texto tiver dois-pontos (`:`), coloque-o entre aspas. A `data` precisa ser a mesma do nome do arquivo.

## Corpo

- Cada seção começa com `# Nome da seção`. O sumário da capa e o do Kindle saem daí.
  Se a seção tiver `ilustracao` no `meu-jornal.yaml`, ela entra sozinha embaixo do título.
- Cada matéria começa com `## Título`. Logo abaixo, uma linha fina opcional em itálico: `*texto*`.
- Termine cada matéria com o link da fonte: `[Nome da fonte](https://...)`.
- Subtítulos dentro de uma matéria longa: `### Subtítulo`.
- Selos no fim do título: `[Novo]{.selo}` ou `[Últimos dias]{.selo}`.
- Citações: linhas começando com `> `.
- "Mundo em poucas linhas" vai dentro de `::: mundo` … `:::` (letra um pouco menor).
- Lista de eventos ou estreias: dentro de `::: em-cartaz` … `:::`, uma linha por item
  (`- **Nome** · Local · datas`). Vira o quadro "Em cartaz".

## Imagens

Numa linha sozinha, com linha em branco antes e depois:

```
![Legenda. [Crédito: Museu X, domínio público]{.credito}](https://endereco-direto-da-imagem.jpg)
```

No Kindle, a imagem é baixada, fica em tons de cinza e ganha uma moldura clássica (pinturas
e fotos) ou entra sem fundo (gravuras e desenhos em fundo claro). Para escolher, ponha
`{.moldura}` ou `{.recorte}` logo depois do `)`. Logotipo: `{.logo}` (sai pequeno).
No Wikimedia Commons, use o arquivo original ou a miniatura de 960px.
Se a imagem não baixar, ela só fica de fora. Use só imagens de domínio público ou licença
aberta (Wikimedia Commons, The Met Open Access, Art Institute of Chicago, Cleveland Museum of Art), e confira a
licença na página de cada uma. Em CC BY e CC BY-SA, o crédito precisa ter o autor, a licença e o link:
`[Foto: Nome do autor, [CC BY-SA 4.0](https://pagina-da-imagem)]{.credito}`.

## Tabuleiro de xadrez (opcional)

Para quem quiser uma seção de xadrez, o EPUB desenha o tabuleiro a partir da posição (FEN):

````
```tabuleiro
fen: r1bqkbnr/pppp1ppp/2n5/4p3/4P3/5N2/PPPP1PPP/RNBQKB1R w KQkq - 2 3
legenda: Brancas jogam e ganham material.
```
````

(No e-mail e no site o tabuleiro ainda não aparece desenhado.)

## Conferir antes de salvar

```
python3 -m pip install -r requirements.txt   # e o pandoc instalado
python3 scripts/conferir.py edicoes/AAAA-MM-DD.md      # diz se falta ou sobrou alguma coisa
python3 scripts/montar_epub.py edicoes/AAAA-MM-DD.md -o saida
python3 scripts/montar_html.py email edicoes/AAAA-MM-DD.md -o saida
```
