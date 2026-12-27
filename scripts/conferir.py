# Aurora Gazette · Copyright (c) 2026 Bru Z. · https://github.com/bru-z/aurora-gazette
# SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0
"""Confere se uma edição está completa antes de montar e enviar.
Checks that an edition is complete before it is built and sent.

Uso / Usage:
    python scripts/conferir.py edicoes/2027-01-04.md

Pega o que costuma dar errado quando a IA para no meio ou quando se copia só um pedaço:
cabeçalho faltando, edição sem matéria, texto cortado, bloco sem fechar, data trocada.
Se achar um problema, explica e termina com erro. Seção do dia que ficou de fora é só aviso.
"""
from __future__ import annotations

import argparse
import datetime as dt
import re
import sys
from pathlib import Path

import yaml

import config

RE_EDICAO = re.compile(r"^---\s*\n(.*?)\n---\s*\n(.*)$", re.S)


def separar(texto: str) -> tuple[str, str] | None:
    m = RE_EDICAO.match(texto)
    return (m.group(1), m.group(2)) if m else None


def ultima_linha_cortada(corpo: str) -> str | None:
    """Devolve a última linha se a edição parece ter parado no meio de uma frase."""
    linhas = [l.strip() for l in corpo.splitlines() if l.strip()]
    if not linhas:
        return None
    ultima = linhas[-1]
    if ultima.startswith("#"):
        return ultima  # termina num título, sem o texto dele
    if ultima.startswith(("- ", "* ", "+ ", "|", ">", ":::", "```")):
        return None    # itens de lista e blocos podem acabar sem ponto
    return ultima if ultima[-1].isalnum() or ultima[-1] in ",;:-–—([“«/=&%" else None


def problemas(texto: str, en: bool, data: dt.date | None = None) -> list[str]:
    """Lista o que impede a edição de sair. `data` é a do nome do arquivo, para comparar."""
    def t(pt: str, ing: str) -> str:
        return ing if en else pt

    partes = separar(texto)
    if not partes:
        return [t("falta o cabeçalho YAML: a edição precisa começar com ele, entre duas linhas '---'",
                  "missing YAML header: the edition must start with it, between two '---' lines")]
    erros = []
    try:
        meta = config.ler_cabecalho(partes[0])
    except (yaml.YAMLError, ValueError) as erro:
        return [t(f"o cabeçalho tem erro: {erro}", f"the header has a mistake: {erro}")]
    if not isinstance(meta, dict):
        return [t("o cabeçalho está fora do formato (veja guia/FORMATO.md)",
                  "the header is not in the right format (see guia/FORMAT.en.md)")]
    if not meta.get("manchete"):
        erros.append(t("falta a 'manchete' no cabeçalho", "the header has no 'manchete' (main headline)"))
    try:
        do_cabecalho = config.ler_data(meta.get("data"))
    except ValueError:
        do_cabecalho = None
        erros.append(t(f"a 'data' do cabeçalho precisa ser ano-mês-dia, como 2027-01-04 (veio: {meta.get('data')})",
                       f"the header's 'data' must be year-month-day, like 2027-01-04 (got: {meta.get('data')})"))
    if data and do_cabecalho and do_cabecalho != data:
        erros.append(t(f"o nome do arquivo diz {data}, mas a 'data' do cabeçalho diz {do_cabecalho}",
                       f"the file name says {data}, but the header's 'data' says {do_cabecalho}"))

    corpo = partes[1]
    if not re.search(r"(?m)^# \S", corpo):
        erros.append(t("não há nenhuma seção (linhas que começam com '# ')",
                       "there are no sections (lines starting with '# ')"))
    if not re.search(r"(?m)^## \S", corpo):
        erros.append(t("não há nenhuma matéria (títulos que começam com '## ')",
                       "there are no stories (titles starting with '## ')"))
    if len(re.findall(r"(?m)^\s*```", corpo)) % 2:
        erros.append(t("há um ``` sobrando ou sem fechar; se ele veio da resposta da IA, apague",
                       "there is a stray or unclosed ```; if it came with the AI's reply, delete it"))
    abertos = len(re.findall(r"(?m)^:::+[ \t]*[\w{]", corpo))
    fechados = len(re.findall(r"(?m)^:::+[ \t]*$", corpo))
    if abertos > fechados:
        erros.append(t("um bloco ::: foi aberto e não foi fechado", "a ::: block was opened but never closed"))
    cortada = ultima_linha_cortada(corpo)
    if cortada:
        fim = cortada if len(cortada) <= 60 else "…" + cortada[-60:]
        erros.append(t(f"o texto parece cortado no fim: \"{fim}\". Se está completo, termine com um ponto final",
                       f"the text seems cut off at the end: \"{fim}\". If it is complete, end it with a period"))
    return erros


def secoes_que_faltam(texto: str, cfg: dict, data: dt.date) -> list[str]:
    def limpo(titulo: str) -> str:
        return " ".join(titulo.split("{")[0].split()).casefold()

    tem = {limpo(x) for x in re.findall(r"(?m)^# (.+)$", texto)}
    return [str(s["titulo"]) for s in config.secoes_do_dia(cfg, data) if limpo(str(s["titulo"])) not in tem]


def data_do_nome(caminho: Path) -> dt.date | None:
    try:
        return dt.date.fromisoformat(caminho.stem)
    except ValueError:
        return None


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("edicoes", nargs="+", type=Path)
    a = p.parse_args()
    cfg = config.carregar()
    en = cfg["lingua"] == "en"
    falhou = False
    for caminho in a.edicoes:
        if not caminho.exists():
            falhou = True
            print(f"::error::{caminho}: " + ("file not found" if en else "arquivo não encontrado"))
            continue
        texto = caminho.read_text(encoding="utf-8")
        data = data_do_nome(caminho)
        erros = problemas(texto, en, data)
        for e in erros:
            print(f"::error::{caminho.name}: {e}")
        if erros:
            falhou = True
            continue
        faltam = secoes_que_faltam(texto, cfg, data) if data else []
        if faltam:
            print(f"::warning::{caminho.name}: " +
                  ("sections due today that are not in the edition: " if en else
                   "seções do dia que não estão na edição: ") + ", ".join(faltam))
        print(f"{caminho.name}: " + ("complete ✓" if en else "edição completa ✓"))
    if falhou:
        sys.exit(1)


if __name__ == "__main__":
    main()
