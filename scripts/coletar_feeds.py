# Aurora Gazette · Copyright (c) 2026 Bru Z. · https://github.com/bru-z/aurora-gazette
# SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0
"""Busca as notícias recentes dos feeds RSS de cada seção.

Uso: python scripts/coletar_feeds.py [-o coleta.json]

Guarda, por seção, título, link, data e um resumo curto de cada notícia das últimas
`horas` horas (padrão 36). Um feed que falha ou demora demais só gera um aviso.
"""
from __future__ import annotations

import argparse
import datetime as dt
import html
import json
import re
import socket
import sys
import threading
from calendar import timegm

import feedparser

import config

USER_AGENT = "MeuJornalPessoal/1.0 (leitor de RSS pessoal)"
ESPERA = 20   # segundos sem nenhuma resposta até desistir de um site
LIMITE = 60   # segundos no total para cada feed, mesmo que ele responda aos pouquinhos


def limpar(texto: str, limite: int = 500) -> str:
    texto = re.sub(r"<[^>]+>", " ", texto or "")
    texto = html.unescape(re.sub(r"\s+", " ", texto)).strip()
    return texto[:limite] + ("…" if len(texto) > limite else "")


def ler_feed(url: str, desde: dt.datetime, maximo: int) -> list[dict]:
    feed = feedparser.parse(url, agent=USER_AGENT)
    if feed.bozo and not feed.entries:
        raise RuntimeError(str(feed.get("bozo_exception", "feed inválido")))
    itens = []
    for e in feed.entries:
        quando = e.get("published_parsed") or e.get("updated_parsed")
        data = dt.datetime.fromtimestamp(timegm(quando), dt.timezone.utc) if quando else None
        if data and data < desde:
            continue
        itens.append({
            "titulo": limpar(e.get("title", ""), 200),
            "link": e.get("link", ""),
            "data": data.isoformat() if data else "",
            "resumo": limpar(e.get("summary", "")),
            "fonte": limpar(feed.feed.get("title", url), 80),
        })
        if len(itens) >= maximo:
            break
    return itens


def com_limite(funcao, *args):
    """Roda a função e desiste depois de LIMITE segundos: um site travado não pode parar o jornal."""
    resultado = {}

    def rodar() -> None:
        try:
            resultado["valor"] = funcao(*args)
        except Exception as erro:  # noqa: BLE001
            resultado["erro"] = erro

    linha = threading.Thread(target=rodar, daemon=True)
    linha.start()
    linha.join(LIMITE)
    erro = resultado.get("erro")
    if linha.is_alive() or isinstance(erro, TimeoutError) or "timed out" in str(erro):
        raise TimeoutError("o site demorou demais para responder / the site took too long to answer")
    if erro:
        raise erro
    return resultado["valor"]


def coletar(cfg: dict, horas: int = 36) -> dict:
    antes = socket.getdefaulttimeout()
    socket.setdefaulttimeout(ESPERA)
    try:
        return _coletar(cfg, horas)
    finally:
        socket.setdefaulttimeout(antes)


def _coletar(cfg: dict, horas: int) -> dict:
    desde = dt.datetime.now(dt.timezone.utc) - dt.timedelta(hours=horas)
    maximo = int(cfg["ia"]["noticias_por_feed"])
    saida = {}
    for s in cfg["secoes"]:
        itens = []
        for url in s.get("feeds") or []:
            try:
                novos = com_limite(ler_feed, url, desde, maximo)
                print(f"  {s['titulo']}: {len(novos):2d} de {url}", file=sys.stderr)
                itens += novos
            except Exception as erro:  # noqa: BLE001
                print(f"::warning::Feed não abriu ({url}): {erro}", file=sys.stderr)
        if itens:
            saida[s["titulo"]] = itens
    return saida


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("-o", "--saida", default="coleta.json")
    p.add_argument("--horas", type=int, default=36)
    a = p.parse_args()
    dados = coletar(config.carregar(), a.horas)
    with open(a.saida, "w", encoding="utf-8") as f:
        json.dump(dados, f, ensure_ascii=False, indent=1)
    print(f"{sum(len(v) for v in dados.values())} notícias salvas em {a.saida}")


if __name__ == "__main__":
    main()
