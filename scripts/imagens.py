# Aurora Gazette · Copyright (c) 2026 Bru Z. · https://github.com/bru-z/aurora-gazette
# SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0
"""Tratamento das imagens para o Kindle: tons de cinza, fundo liso transparente e moldura."""
from __future__ import annotations

from pathlib import Path

from PIL import Image, ImageDraw


def salvar_png(img: Image.Image, destino: Path, cores: int = 16) -> None:
    """PNG em tons de cinza, com poucos tons (o Kindle mostra 16), para ficar leve."""
    if img.mode == "LA":
        cinza = img.getchannel("L").quantize(cores, method=Image.Quantize.MEDIANCUT,
                                             dither=Image.Dither.NONE).convert("L")
        alfa = img.getchannel("A").point(lambda v: 0 if v < 12 else v)
        Image.merge("LA", (cinza, alfa)).save(destino, "PNG", optimize=True)
    else:
        img.convert("L").quantize(cores, dither=Image.Dither.NONE).save(destino, "PNG", optimize=True)


def _borda(img: Image.Image, largura: int) -> list[int]:
    w, h = img.size
    px = []
    for caixa in [(0, 0, w, largura), (0, h - largura, w, h),
                  (0, 0, largura, h), (w - largura, 0, w, h)]:
        px += list(img.crop(caixa).getdata())
    return px


def fundo_liso(img: Image.Image) -> bool:
    """True quando a imagem é uma figura sobre fundo claro e uniforme (gravura,
    desenho, objeto fotografado em fundo branco): dá para tirar o fundo."""
    g = img.convert("L")
    borda = _borda(g, max(3, min(g.size) // 40))
    return sum(1 for v in borda if v > 225) / len(borda) > 0.96


def tirar_fundo(img: Image.Image) -> Image.Image:
    """Papel vira transparente: quanto mais claro o ponto, mais transparente."""
    g = img.convert("L")
    borda = sorted(_borda(g, max(3, min(g.size) // 40)))
    branco = max(150, min(255, borda[len(borda) // 2] - 6))
    g = g.point(lambda v: 255 if v >= branco else int(v * 255 / branco))
    alfa = g.point(lambda v: 255 - v if v < 250 else 0).point(lambda v: min(255, v * 3))
    return Image.merge("LA", (g, alfa))


def emoldurar(img: Image.Image, u: int | None = None) -> Image.Image:
    """Moldura simples: um filete duplo por fora e um fino junto da imagem.
    A moldura soma 12*u em cada medida."""
    img = img.convert("L")
    w, h = img.size
    u = u or max(3, round(min(w, h) * 0.011))
    f = u * 6
    W, H = w + 2 * f, h + 2 * f
    out = Image.new("L", (W, H), 255)
    out.paste(img, (f, f))
    d = ImageDraw.Draw(out)
    fino = max(1, u // 3)
    d.rectangle([u, u, W - 1 - u, H - 1 - u], outline=0, width=fino)
    d.rectangle([round(u * 2.2), round(u * 2.2), W - 1 - round(u * 2.2), H - 1 - round(u * 2.2)],
                outline=0, width=fino)
    d.rectangle([f - 1, f - 1, W - f, H - f], outline=0, width=fino)
    return out


def ilustracao_para_kindle(origem: Path, destino: Path) -> None:
    """Prepara uma ilustração escolhida pela pessoa: tons de cinza, sem fundo, leve."""
    img = Image.open(origem)
    if img.mode in ("RGBA", "LA", "PA") or (img.mode == "P" and "transparency" in img.info):
        img = img.convert("RGBA")
        cinza = img.convert("L")
        img = Image.merge("LA", (cinza, img.getchannel("A")))
    else:
        img = img.convert("L")
        img = tirar_fundo(img) if fundo_liso(img) else img
    img.thumbnail((1000, 1000), Image.LANCZOS)
    salvar_png(img, destino)
