#!/usr/bin/env python3
# Aurora Gazette · Copyright (c) 2026 Bru Z. · https://github.com/bru-z/aurora-gazette
# SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0
"""Monta o EPUB de uma edição do seu jornal.

Uso:
    python scripts/montar_epub.py edicoes/2027-01-04.md -o saida/

O arquivo da edição é Markdown com um cabeçalho YAML (veja guia/FORMATO.md).
O script baixa as imagens indicadas, deixa tudo em tons de cinza, desenha o
cabeçalho, a capa e os tabuleiros de xadrez e chama o pandoc para gerar o EPUB.
"""
from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import io
import re
import subprocess
import sys
import tempfile
import unicodedata
import urllib.request
from pathlib import Path

import yaml
from PIL import Image, ImageDraw, ImageFont, ImageOps

import config
import imagens

RAIZ = Path(__file__).resolve().parent.parent
FONTES = RAIZ / "fontes"
CSS = RAIZ / "estilo" / "jornal.css"
LIMPEZA = RAIZ / "scripts" / "limpeza.lua"

CFG = config.carregar()
NOME = CFG["jornal"]["nome"]
LEMA = CFG["jornal"]["lema"]
CIDADE = CFG["jornal"].get("cidade") or ""
PRIMEIRA_EDICAO = CFG["jornal"].get("primeira_edicao")
if PRIMEIRA_EDICAO:
    try:
        PRIMEIRA_EDICAO = config.ler_data(PRIMEIRA_EDICAO)
    except ValueError:
        sys.exit("\n".join(config.problemas(CFG)))
VISUAL = CFG["visual"]
ILUS = VISUAL["ilustracoes"]
ILUSTRACAO_DA_SECAO = {str(s.get("titulo", "")).strip(): s.get("ilustracao")
                       for s in CFG["secoes"] if isinstance(s, dict) and s.get("ilustracao")}
TX = config.textos(CFG)
DIAS, MESES = TX["dias"], TX["meses"]
USER_AGENT = "MeuJornalPessoal/1.0 (jornal pessoal; montagem de EPUB)"
MAX_IMAGEM = (1000, 1300)
LIMITE_DOWNLOAD = 20 * 1024 * 1024

ARQUIVO_DA_FONTE = {"classica": "OldStandard-Bold.ttf", "gotica": "UnifrakturMaguntia-Book.ttf",
                    "cursiva": "PinyonScript-Regular.ttf"}
FAMILIA_DA_FONTE = {"classica": '"Old Standard", serif', "gotica": '"UnifrakturMaguntia", serif',
                    "cursiva": '"Pinyon Script", "Old Standard", serif'}
FONTE_TITULO = FONTES / ARQUIVO_DA_FONTE[VISUAL["fonte_do_nome"]]
FONTE_REGULAR = FONTES / "OldStandard-Regular.ttf"
FONTE_NEGRITO = FONTES / "OldStandard-Bold.ttf"
FONTE_ITALICO = FONTES / "OldStandard-Italic.ttf"
FONTES_XADREZ = [
    "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    "/usr/share/fonts/dejavu/DejaVuSans.ttf",
    "/usr/share/fonts/truetype/freefont/FreeSerif.ttf",
]


def aviso(msg: str) -> None:
    print(f"::warning::{msg}", file=sys.stderr)


# ---------------------------------------------------------------- leitura

# A Wikimedia só entrega miniaturas nestas larguras: https://www.mediawiki.org/wiki/Common_thumbnail_sizes
LARGURAS_WIKIMEDIA = (250, 330, 500, 960, 1280, 1920, 3840)


def arrumar_wikimedia(corpo: str) -> str:
    """Troca larguras que a Wikimedia recusa (ex.: 800px) pela aceita logo acima (960px)."""
    def trocar(m: re.Match) -> str:
        pedida = int(m.group(2))
        return f"{m.group(1)}{next((n for n in LARGURAS_WIKIMEDIA if n >= pedida), 3840)}px-"
    return re.sub(r"(https://upload\.wikimedia\.org/\S+?/thumb/\S+?/)(\d+)px-", trocar, corpo)


def uma_linha(texto) -> str:
    """Junta num texto só o que veio quebrado em várias linhas."""
    return " ".join(str(texto).split())


def ler_edicao(caminho: Path) -> tuple[dict, str]:
    texto = caminho.read_text(encoding="utf-8")
    m = re.match(r"^---\s*\n(.*?)\n---\s*\n(.*)$", texto, re.S)
    if not m:
        sys.exit(f"{caminho}: falta o cabeçalho YAML entre linhas '---'.")
    meta = config.ler_cabecalho(m.group(1))
    corpo = arrumar_wikimedia(m.group(2))
    for campo in ("data", "manchete"):
        if not meta.get(campo):
            sys.exit(f"{caminho}: o cabeçalho precisa do campo '{campo}'.")
    try:
        meta["data"] = config.ler_data(meta["data"])
    except ValueError:
        sys.exit(f"{caminho}: a data precisa ser ano-mês-dia / the date must be year-month-day: 2027-01-04")
    for campo in ("manchete", "linha_fina"):
        if meta.get(campo):
            meta[campo] = uma_linha(meta[campo])
    meta["chamadas"] = [uma_linha(c) for c in meta.get("chamadas") or []]
    return meta, corpo


def linha_da_data(data: dt.date) -> str:
    if CFG["lingua"] == "en":
        texto = f"{DIAS[data.weekday()]}, {MESES[data.month - 1]} {data.day}, {data.year}"
    else:
        texto = (f"{DIAS[data.weekday()]}, {data.day} de "
                 f"{MESES[data.month - 1]} de {data.year}")
    texto = f"{CIDADE}, {texto}" if CIDADE else texto[0].upper() + texto[1:]
    numero = (data - PRIMEIRA_EDICAO).days + 1 if PRIMEIRA_EDICAO else 0
    if numero >= 1:
        texto += " · " + TX["edicao_n"].format(n=numero)
    return texto


def data_curta(data: dt.date) -> str:
    if CFG["lingua"] == "en":
        return f"{MESES[data.month - 1]} {data.day}, {data.year}"
    return f"{data.day:02d}/{data.month:02d}/{data.year}"


def slug(texto: str) -> str:
    t = unicodedata.normalize("NFKD", texto).encode("ascii", "ignore").decode()
    t = re.sub(r"[^a-zA-Z0-9]+", "-", t).strip("-").lower()
    return t or "secao"


# ---------------------------------------------------------------- imagens

def baixar_imagem(url: str, pasta: Path, base: str, estilo: str = "") -> str | None:
    """Baixa a imagem, deixa em tons de cinza e decide como ela entra:
    - com fundo transparente (PNG recortado) ou fundo liso e claro (gravura, desenho
      sobre papel): entra sem fundo, como figura solta;
    - o resto (pinturas, fotos): entra numa moldura clássica.
    `estilo` pode forçar: "moldura" ou "recorte" (vindos de {.moldura} / {.recorte})."""
    try:
        req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
        with urllib.request.urlopen(req, timeout=40) as r:
            dados = r.read(LIMITE_DOWNLOAD + 1)
        if len(dados) > LIMITE_DOWNLOAD:
            raise ValueError("imagem grande demais")
        img = Image.open(io.BytesIO(dados))
        img = ImageOps.exif_transpose(img)
        transparente = img.mode in ("RGBA", "LA", "PA") or (
            img.mode == "P" and "transparency" in img.info)
        if transparente:
            img = img.convert("RGBA")
            alfa = img.getchannel("A")
            transparente = alfa.getextrema()[0] < 128  # tem área transparente de verdade
            img = img.convert("LA") if transparente else img.convert("L")
        else:
            img = img.convert("L")
        img.thumbnail(MAX_IMAGEM, Image.LANCZOS)
        if estilo == "moldura":
            transparente = False
        if transparente and img.mode == "LA":
            cinza = ImageOps.autocontrast(img.getchannel("L"), cutoff=0.5)
            img = Image.merge("LA", (cinza, img.getchannel("A")))
            nome = f"{base}.png"
            imagens.salvar_png(img, pasta / nome)
            return nome
        img = img.convert("L") if img.mode != "L" else img
        img = ImageOps.autocontrast(img, cutoff=0.5)
        if estilo == "recorte" or (estilo != "moldura" and imagens.fundo_liso(img)):
            nome = f"{base}.png"
            imagens.salvar_png(imagens.tirar_fundo(img), pasta / nome)
            return nome
        img = imagens.emoldurar(img)
        nome = f"{base}.jpg"
        img.save(pasta / nome, "JPEG", quality=80, optimize=True)
        return nome
    except Exception as erro:  # noqa: BLE001 - qualquer falha só tira a imagem
        aviso(f"Imagem não entrou na edição ({url}): {erro}")
        return None


def fonte(caminho, tamanho):
    return ImageFont.truetype(str(caminho), tamanho)


def fonte_xadrez(tamanho):
    for c in FONTES_XADREZ:
        if Path(c).exists():
            return ImageFont.truetype(c, tamanho)
    sys.exit("Nenhuma fonte com peças de xadrez encontrada (instale fonts-dejavu-core).")


def desenhar_tabuleiro(fen: str, destino: Path) -> None:
    campos = fen.split()
    linhas = campos[0].split("/")
    if len(linhas) != 8:
        raise ValueError(f"FEN inválida: {fen}")
    pretas_embaixo = len(campos) > 1 and campos[1] == "b"
    casa, borda = 100, 44
    lado = casa * 8 + borda * 2
    img = Image.new("L", (lado, lado), 255)
    d = ImageDraw.Draw(img)
    pecas_cheias = {"k": "♚", "q": "♛", "r": "♜",
                    "b": "♝", "n": "♞", "p": "♟"}
    pecas_vazadas = {"k": "♔", "q": "♕", "r": "♖",
                     "b": "♗", "n": "♘", "p": "♙"}
    f_peca = fonte_xadrez(84)
    f_coord = fonte(FONTE_REGULAR, 26)
    for r, linha in enumerate(linhas):
        c = 0
        for ch in linha:
            if ch.isdigit():
                c += int(ch)
                continue
            lin, col = (7 - r, 7 - c) if pretas_embaixo else (r, c)
            x, y = borda + col * casa, borda + lin * casa
            centro = (x + casa / 2, y + casa / 2 + 4)
            cheia = pecas_cheias[ch.lower()]
            if ch.isupper():
                d.text(centro, cheia, font=f_peca, fill=255, anchor="mm")
                d.text(centro, pecas_vazadas[ch.lower()], font=f_peca, fill=0, anchor="mm")
            else:
                d.text(centro, cheia, font=f_peca, fill=0, anchor="mm")
            c += 1
    # casas por baixo das peças: redesenha o fundo onde não há peça
    fundo = Image.new("L", (lado, lado), 255)
    fd = ImageDraw.Draw(fundo)
    for lin in range(8):
        for col in range(8):
            escura = (lin + col) % 2 == 1
            x, y = borda + col * casa, borda + lin * casa
            fd.rectangle([x, y, x + casa - 1, y + casa - 1], fill=175 if escura else 238)
    fd.rectangle([borda - 3, borda - 3, borda + casa * 8 + 2, borda + casa * 8 + 2], outline=0, width=3)
    colunas = "abcdefgh"
    for i in range(8):
        letra = colunas[7 - i] if pretas_embaixo else colunas[i]
        numero = str(i + 1) if pretas_embaixo else str(8 - i)
        fd.text((borda + i * casa + casa / 2, lado - borda / 2), letra, font=f_coord, fill=0, anchor="mm")
        fd.text((borda / 2, borda + i * casa + casa / 2), numero, font=f_coord, fill=0, anchor="mm")
    # junta: onde a camada de peças não é branca, usa a peça; o resto, o fundo
    mascara_preto = img.point(lambda v: 255 if v < 128 else 0)
    camada_branca = Image.new("L", (lado, lado), 255)
    # áreas brancas preenchidas das peças brancas: detecta pelo glifo cheio
    preench = Image.new("L", (lado, lado), 0)
    pd = ImageDraw.Draw(preench)
    for r, linha in enumerate(linhas):
        c = 0
        for ch in linha:
            if ch.isdigit():
                c += int(ch)
                continue
            if ch.isupper():
                lin, col = (7 - r, 7 - c) if pretas_embaixo else (r, c)
                centro = (borda + col * casa + casa / 2, borda + lin * casa + casa / 2 + 4)
                pd.text(centro, pecas_cheias[ch.lower()], font=f_peca, fill=255, anchor="mm")
            c += 1
    final = Image.composite(camada_branca, fundo, preench)
    final = Image.composite(Image.new("L", (lado, lado), 0), final, mascara_preto)
    final.save(destino, "PNG", optimize=True)


def quebrar(texto: str, f, largura: int, d: ImageDraw.ImageDraw) -> list[str]:
    palavras, linhas, atual = texto.split(), [], ""
    for p in palavras:
        teste = (atual + " " + p).strip()
        if d.textlength(teste, font=f) <= largura or not atual:
            atual = teste
        else:
            linhas.append(atual)
            atual = p
    if atual:
        linhas.append(atual)
    return linhas


def ilustracao(chave_ou_caminho: str | None) -> Path | None:
    """Caminho de uma ilustração escolhida no meu-jornal.yaml, se existir."""
    if not chave_ou_caminho:
        return None
    p = RAIZ / str(chave_ou_caminho)
    if not p.exists():
        aviso(f"Ilustração não encontrada: {chave_ou_caminho}")
        return None
    return p


def imagem_cabecalho(larg: int, alt: int) -> Image.Image:
    """Nome do jornal na fonte escolhida e, se houver, a ilustração do cabeçalho
    de cada lado (a da direita espelhada, as duas viradas para o nome)."""
    img = Image.new("L", (larg, alt), 255)
    d = ImageDraw.Draw(img)
    w = 0
    lado = ilustracao(ILUS.get("cabecalho"))
    if lado:
        fig = Image.open(lado).convert("RGBA")
        fundo = Image.new("RGBA", fig.size, (255, 255, 255, 255))
        fig = Image.alpha_composite(fundo, fig).convert("L")
        h = int(alt * 0.98)
        w = int(fig.width * h / fig.height)
        fig = fig.resize((w, h), Image.LANCZOS)
        topo = (alt - h) // 2
        img.paste(fig, (0, topo))
        img.paste(ImageOps.mirror(fig), (larg - w, topo))
    espaco = larg - 2 * w - 16
    tam = int(alt * 0.62)
    while tam > 20 and d.textlength(NOME, font=fonte(FONTE_TITULO, tam)) > espaco:
        tam -= 2
    d.text((larg / 2, alt * 0.56), NOME, font=fonte(FONTE_TITULO, tam), fill=0, anchor="mm")
    return img


def desenhar_cabecalho(destino: Path) -> None:
    imagem_cabecalho(1500, 300).save(destino, "PNG", optimize=True)



def desenhar_capa(meta: dict, destino: Path, secoes: list[str] | None = None,
                  foto: tuple[Path, str] | None = None) -> None:
    """Primeira página como imagem (capa do EPUB), com moldura em volta e, quando
    houver, a ilustração da capa logo abaixo da manchete."""
    larg_t, alt_t, u = 1264, 1680, 6
    larg, alt = larg_t - 12 * u, alt_t - 12 * u   # área dentro da moldura
    margem = 46
    imagem_foto = None
    if foto:
        bruta = Image.open(foto[0])
        if bruta.mode in ("LA", "RGBA", "PA", "P"):
            bruta = bruta.convert("RGBA")
            fundo = Image.new("RGBA", bruta.size, (255, 255, 255, 255))
            bruta = Image.alpha_composite(fundo, bruta)
        imagem_foto = bruta.convert("L")
    for escala in (1.0, 0.92, 0.85, 0.78, 0.7, 0.62):
        img = Image.new("L", (larg, alt), 255)
        d = ImageDraw.Draw(img)
        y = 26
        f_lema = fonte(FONTE_REGULAR, 26)
        lema = "   ".join(LEMA.upper())  # espaçado, como nos jornais antigos
        d.text((larg / 2, y), lema, font=f_lema, fill=60, anchor="mt")
        y += 44
        d.line([(margem, y), (larg - margem, y)], fill=0, width=2)
        y += 22
        cab = imagem_cabecalho(larg - 2 * margem + 40, 190)
        img.paste(cab, (margem - 20, y))
        y += 190 + 20
        f_data = fonte(FONTE_ITALICO, 30)
        d.text((larg / 2, y), linha_da_data(meta["data"]), font=f_data, fill=0, anchor="mt")
        y += 52
        d.line([(margem, y), (larg - margem, y)], fill=0, width=5)
        d.line([(margem, y + 10), (larg - margem, y + 10)], fill=0, width=2)
        y += 50
        f_man = fonte(FONTE_NEGRITO, int(74 * escala))
        for linha in quebrar(str(meta["manchete"]), f_man, larg - 2 * margem, d):
            d.text((larg / 2, y), linha, font=f_man, fill=0, anchor="mt")
            y += int(88 * escala)
        if meta.get("linha_fina"):
            y += 8
            f_lf = fonte(FONTE_ITALICO, int(38 * escala))
            for linha in quebrar(str(meta["linha_fina"]), f_lf, larg - 2 * margem, d):
                d.text((larg / 2, y), linha, font=f_lf, fill=60, anchor="mt")
                y += int(50 * escala)
        if imagem_foto is not None:
            y += 26
            fw, fh = imagem_foto.size
            k = min(larg * 0.54 / fw, alt * 0.28 * escala / fh)
            fo = imagem_foto.resize((int(fw * k), int(fh * k)), Image.LANCZOS)
            img.paste(fo, ((larg - fo.width) // 2, y))
            y += fo.height + 12
            if foto[1]:
                f_leg = fonte(FONTE_ITALICO, int(28 * escala))
                for linha in quebrar(foto[1], f_leg, larg - 2 * margem - 120, d):
                    d.text((larg / 2, y), linha, font=f_leg, fill=40, anchor="mt")
                    y += int(38 * escala)
        else:
            y += 26
            d.line([(larg / 2 - 120, y), (larg / 2 + 120, y)], fill=0, width=2)
        y += 30
        f_ch = fonte(FONTE_REGULAR, int(38 * escala))
        for chamada in meta.get("chamadas", [])[:3]:
            linhas = quebrar(str(chamada), f_ch, larg - 2 * margem - 50, d)
            d.rectangle([margem, y + 14 * escala, margem + 16 * escala, y + 30 * escala], fill=0)
            for linha in linhas:
                d.text((margem + 50, y), linha, font=f_ch, fill=0)
                y += int(50 * escala)
            y += int(20 * escala)
        frase = meta.get("frase_do_dia") or meta.get("frase_estoica") or {}
        if frase.get("texto"):
            y += 16
            f_fr = fonte(FONTE_ITALICO, int(34 * escala))
            f_au = fonte(FONTE_REGULAR, int(28 * escala))
            linhas = quebrar(f"“{frase['texto']}”", f_fr, larg - 2 * margem - 80, d)
            topo = y
            y += 30
            for linha in linhas:
                d.text((larg / 2, y), linha, font=f_fr, fill=0, anchor="mt")
                y += int(46 * escala)
            if frase.get("autor"):
                y += 6
                d.text((larg / 2, y), f"— {frase['autor']}", font=f_au, fill=0, anchor="mt")
                y += int(42 * escala)
            y += 18
            d.rectangle([margem, topo, larg - margem, y], outline=0, width=2)
        if secoes and imagem_foto is None:
            y += 36
            f_sec = fonte(FONTE_REGULAR, int(30 * escala))
            texto = "  ·  ".join(secoes)
            d.text((larg / 2, y), TX["nesta_edicao"].upper(), font=fonte(FONTE_NEGRITO, int(28 * escala)),
                   fill=0, anchor="mt")
            y += int(46 * escala)
            for linha in quebrar(texto, f_sec, larg - 2 * margem, d):
                d.text((larg / 2, y), linha, font=f_sec, fill=0, anchor="mt")
                y += int(42 * escala)
        if y < alt - 60:
            break
    d.line([(margem, alt - 40), (larg - margem, alt - 40)], fill=0, width=2)
    imagens.emoldurar(img, u).save(destino, "JPEG", quality=88, optimize=True)


# ---------------------------------------------------------------- texto

def bloco_ilustracao(origem: Path | None, pasta: Path, classe: str) -> list[str]:
    """Copia uma ilustração escolhida pela pessoa para a edição, pronta para o Kindle."""
    if not origem:
        return []
    nome = f"ilus-{slug(origem.stem)}.png"
    if not (pasta / nome).exists():
        imagens.ilustracao_para_kindle(origem, pasta / nome)
    return ["", f"::: {classe}", f"![]({nome}){{.{classe}}}", ":::", ""]


RE_IMAGEM = re.compile(r"^!\[(?P<alt>.*)\]\((?P<url>https?://[^\s)]+)\)(?P<resto>\{[^}]*\})?\s*$")
RE_TABULEIRO = re.compile(r"^```\s*tabuleiro\s*\n(.*?)\n```\s*$", re.S | re.M)


def preparar_corpo(corpo: str, pasta: Path) -> tuple[str, list[tuple[str, str]]]:
    contador = {"img": 0, "tab": 0}
    divisoria = ilustracao(ILUS.get("divisoria"))

    def troca_tabuleiro(m):
        dados = {}
        for linha in m.group(1).splitlines():
            if ":" in linha:
                k, v = linha.split(":", 1)
                dados[k.strip().lower()] = v.strip()
        fen = dados.get("fen")
        if not fen:
            aviso("Bloco de tabuleiro sem 'fen:'; ficou de fora.")
            return ""
        contador["tab"] += 1
        nome = f"tabuleiro-{contador['tab']}.png"
        try:
            desenhar_tabuleiro(fen, pasta / nome)
        except Exception as erro:  # noqa: BLE001
            aviso(f"Tabuleiro não desenhado: {erro}")
            return ""
        legenda = dados.get("legenda", "Posição do desafio")
        return f"![{legenda}]({nome})"

    corpo = RE_TABULEIRO.sub(troca_tabuleiro, corpo)

    saida, secoes = [], []
    antes_eram_artigos = False
    abrir_capitular = False
    linhas = corpo.splitlines()
    i = 0
    while i < len(linhas):
        linha = linhas[i]
        m = RE_IMAGEM.match(linha)
        if m:
            url = m.group("url")
            contador["img"] += 1
            ext_hash = hashlib.sha1(url.encode()).hexdigest()[:8]
            resto = m.group("resto") or ""
            logo = ".logo" in resto
            estilo = ("recorte" if logo or ".recorte" in resto or ".sem-moldura" in resto
                      else "moldura" if ".moldura" in resto else "")
            nome = baixar_imagem(url, pasta, f"img-{contador['img']}-{ext_hash}", estilo)
            if nome:
                classe = ("{.logo}" if logo else "{.figura-solta}" if nome.endswith(".png")
                          else "{.emoldurada}")
                saida.append(f"![{m.group('alt')}]({nome}){classe}")
            i += 1
            continue
        if linha.startswith("# "):
            titulo = linha[2:].strip()
            if "{" not in titulo:
                ident = "sec-" + slug(titulo)
                linha = f"# {titulo} {{#{ident}}}"
            else:
                ident = re.search(r"#([\w-]+)", titulo)
                ident = ident.group(1) if ident else slug(titulo)
                titulo = titulo.split("{")[0].strip()
            secoes.append((titulo, ident))
            antes_eram_artigos = False
            abrir_capitular = True
            saida.append(linha)
            saida += bloco_ilustracao(ilustracao(ILUSTRACAO_DA_SECAO.get(titulo)), pasta, "vinheta")
            i += 1
            continue
        if linha.strip() in ("::: em-cartaz", "::: {.em-cartaz}"):
            saida += ["::: em-cartaz", "", "::: em-cartaz-titulo", TX["em_cartaz"], ":::", ""]
            i += 1
            continue
        if linha.startswith("## "):
            if antes_eram_artigos:  # entre matérias: a divisória escolhida ou uma linha fina
                saida += bloco_ilustracao(divisoria, pasta, "divisoria") or ["", "---", ""]
            antes_eram_artigos = True
            saida.append(linha)
            i += 1
            continue
        primeiro = linha[:1]
        if (abrir_capitular and linha.strip() and (primeiro.isalpha() or primeiro in "“\"«")
                and (i == 0 or not linhas[i - 1].strip())):
            bloco = []
            while i < len(linhas) and linhas[i].strip():
                bloco.append(linhas[i])
                i += 1
            saida.extend(["::: abre", *bloco, ":::"])
            abrir_capitular = False
            continue
        saida.append(linha)
        i += 1
    return "\n".join(saida) + "\n", secoes


def capa_em_markdown(meta: dict, secoes: list[tuple[str, str]],
                      foto: tuple[str, str] | None = None) -> str:
    def esc(t):
        return str(t).replace("[", "\\[").replace("]", "\\]")

    partes = [
        f"# {TX['capa']} {{#capa .oculto}}",
        "",
        "::: capa",
        "",
        "::: lema",
        LEMA,
        ":::",
        "",
        "::: cabecalho",
        "![](cabecalho.png){.cabecalho}",
        ":::",
        "",
        "::: dataline",
        esc(linha_da_data(meta["data"])),
        ":::",
        "",
        "::: manchete",
        esc(meta["manchete"]),
        ":::",
        "",
    ]
    if meta.get("linha_fina"):
        partes += ["::: linha-fina-capa", esc(meta["linha_fina"]), ":::", ""]
    if foto:
        partes += ["::: foto-capa", f"![]({foto[0]}){{.ilustracao-capa}}", ":::", ""]
        if foto[1]:
            partes += ["::: legenda-capa", esc(foto[1]), ":::", ""]
    if meta.get("chamadas"):
        partes += ["::: chamadas", ""]
        for c in meta["chamadas"][:3]:
            partes += [f"- {esc(c)}"]
        partes += ["", ":::", ""]
    frase = meta.get("frase_do_dia") or meta.get("frase_estoica") or {}
    if frase.get("texto"):
        partes += ["::: frase", f"“{esc(frase['texto'])}”", ""]
        if frase.get("autor"):
            partes += ["::: autor", f"— {esc(frase['autor'])}", ":::"]
        partes += [":::", ""]
    if secoes:
        partes += ["::: sumario", "", "::: sumario-titulo", TX["nesta_edicao"], ":::", ""]
        for titulo, ident in secoes:
            partes += [f"- [{esc(titulo)}](#{ident})"]
        partes += ["", ":::", ""]
    partes += [":::", ""]
    return "\n".join(partes)


# ---------------------------------------------------------------- montagem

def montar(caminho: Path, pasta_saida: Path) -> Path:
    meta, corpo = ler_edicao(caminho)
    data = meta["data"]
    pasta_saida.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        corpo, secoes = preparar_corpo(corpo, tmp)
        capa = ilustracao(ILUS.get("capa"))
        foto = None
        if capa:
            imagens.ilustracao_para_kindle(capa, tmp / "ilus-capa.png")
            foto = ("ilus-capa.png", "")
        desenhar_cabecalho(tmp / "cabecalho.png")
        desenhar_capa(meta, tmp / "capa.jpg", [t for t, _ in secoes],
                      (tmp / foto[0], foto[1]) if foto else None)
        fim = "\n\n::: fim\n" + "\n".join(bloco_ilustracao(ilustracao(ILUS.get("fim")), tmp, "vinheta"))
        fim += f"\n\n{TX['fim']}\n:::\n"
        (tmp / "edicao.md").write_text(capa_em_markdown(meta, secoes, foto) + "\n" + corpo + fim,
                                       encoding="utf-8")
        titulo = f"{NOME}, {data_curta(data)}"
        metadados = {
            "title": titulo,
            "author": NOME,
            "lang": TX["lang"],
            "date": data.isoformat(),
            "identifier": [{"scheme": "URN", "text": f"urn:{slug(NOME)}:{data.isoformat()}"}],
            "publisher": NOME,
            "description": linha_da_data(data),
            "toc-title": TX["sumario"],
        }
        (tmp / "meta.yaml").write_text(yaml.safe_dump(metadados, allow_unicode=True),
                                       encoding="utf-8")
        css = CSS.read_text(encoding="utf-8")
        css += ("\n/* fontes escolhidas no meu-jornal.yaml */\n"
                f"h1 {{ font-family: {FAMILIA_DA_FONTE[VISUAL['fonte_das_secoes']]}; }}\n")
        if VISUAL["fonte_das_secoes"] == "classica":
            css += "h1 { font-weight: bold; font-size: 1.5em; font-variant: small-caps; }\n"
        (tmp / "jornal.css").write_text(css, encoding="utf-8")
        nome_limpo = unicodedata.normalize("NFKD", NOME).encode("ascii", "ignore").decode()
        nome_arquivo = f"{nome_limpo} {data.isoformat()}.epub"
        destino = pasta_saida / nome_arquivo
        cmd = [
            "pandoc", "edicao.md",
            "--from", "markdown+ascii_identifiers",
            "--to", "epub3",
            "--output", str(destino.resolve()),
            "--metadata-file", "meta.yaml",
            "--lua-filter", str(LIMPEZA),
            "--css", "jornal.css",
            "--epub-cover-image", "capa.jpg",
            "--epub-title-page=false",
            "--split-level=1",
            "--toc-depth=1",
        ]
        fontes = ["OldStandard-Regular.ttf", "OldStandard-Bold.ttf", "OldStandard-Italic.ttf"]
        if VISUAL["fonte_das_secoes"] != "classica":
            fontes.append(ARQUIVO_DA_FONTE[VISUAL["fonte_das_secoes"]])
        for f in fontes:
            cmd += ["--epub-embed-font", str(FONTES / f)]
        subprocess.run(cmd, cwd=tmp, check=True)
    print(f"EPUB pronto: {destino} ({destino.stat().st_size // 1024} KB)")
    return destino


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("edicoes", nargs="+", type=Path, help="arquivos .md das edições")
    p.add_argument("-o", "--saida", type=Path, default=Path("saida"))
    a = p.parse_args()
    for e in a.edicoes:
        montar(e, a.saida)


if __name__ == "__main__":
    main()
