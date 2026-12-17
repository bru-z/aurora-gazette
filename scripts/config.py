"""Lê o meu-jornal.yaml e confere se está tudo certo.

Rodar sozinho (`python scripts/config.py`) mostra um resumo da configuração e aponta
erros de digitação: é o passo "Testar configuração" do tutorial.
"""
from __future__ import annotations

import datetime as dt
import sys
from pathlib import Path
from zoneinfo import ZoneInfo

import yaml

RAIZ = Path(__file__).resolve().parent.parent
ARQUIVO = RAIZ / "meu-jornal.yaml"

DIAS_CURTOS = ["seg", "ter", "qua", "qui", "sex", "sab", "dom"]
FONTES = ["classica", "gotica", "cursiva"]


def carregar(caminho: Path = ARQUIVO) -> dict:
    try:
        cfg = yaml.safe_load(caminho.read_text(encoding="utf-8")) or {}
    except yaml.YAMLError as erro:
        sys.exit(f"Erro de digitação no {caminho.name}:\n{erro}\n"
                 "Dica: confira os espaços no começo da linha indicada e se há dois-pontos "
                 "sem aspas no texto.")
    j = cfg.setdefault("jornal", {})
    j.setdefault("nome", "Meu Jornal")
    j.setdefault("lema", "Notícias · Ideias · Cultura")
    j.setdefault("cidade", "")
    j.setdefault("fuso_horario", "America/Sao_Paulo")
    j.setdefault("idioma", "português do Brasil")
    cfg.setdefault("leitor", {})
    cfg.setdefault("secoes", [])
    ia = cfg.setdefault("ia", {})
    ia.setdefault("modelo", "claude-opus-5-5")
    ia.setdefault("esforco", "medium")
    ia.setdefault("pesquisar_na_web", True)
    ia.setdefault("max_pesquisas", 8)
    ia.setdefault("noticias_por_feed", 15)
    e = cfg.setdefault("entrega", {})
    for k, v in (("kindle", True), ("email", False), ("site", False), ("epub_no_email", True)):
        e.setdefault(k, v)
    v = cfg.get("visual") or {}
    cfg["visual"] = v
    v.setdefault("fonte_do_nome", "classica")
    v.setdefault("fonte_das_secoes", "classica")
    v["ilustracoes"] = {k: (v.get("ilustracoes") or {}).get(k) or ""
                        for k in ("cabecalho", "capa", "fim", "divisoria")}
    return cfg


def hoje(cfg: dict) -> dt.date:
    return dt.datetime.now(ZoneInfo(cfg["jornal"]["fuso_horario"])).date()


def secoes_do_dia(cfg: dict, data: dt.date) -> list[dict]:
    dia = DIAS_CURTOS[data.weekday()]
    return [s for s in cfg["secoes"] if not s.get("dias") or dia in s["dias"]]


def problemas(cfg: dict) -> list[str]:
    erros = []
    try:
        ZoneInfo(cfg["jornal"]["fuso_horario"])
    except Exception:  # noqa: BLE001
        erros.append(f"fuso_horario desconhecido: {cfg['jornal']['fuso_horario']}")
    if not cfg["secoes"]:
        erros.append("nenhuma seção em 'secoes'")
    for i, s in enumerate(cfg["secoes"], 1):
        if not isinstance(s, dict) or not s.get("titulo"):
            erros.append(f"a seção nº {i} está sem 'titulo'")
            continue
        for d in s.get("dias") or []:
            if d not in DIAS_CURTOS:
                erros.append(f"seção '{s['titulo']}': dia '{d}' inválido (use {', '.join(DIAS_CURTOS)})")
        if s.get("ilustracao") and not (RAIZ / str(s["ilustracao"])).exists():
            erros.append(f"seção '{s['titulo']}': não achei a ilustração {s['ilustracao']}")
        for f in s.get("feeds") or []:
            if not str(f).startswith("http"):
                erros.append(f"seção '{s['titulo']}': feed sem http: {f}")
    for k in ("fonte_do_nome", "fonte_das_secoes"):
        if cfg["visual"][k] not in FONTES:
            erros.append(f"visual.{k} deve ser {', '.join(FONTES)}")
    for k, arq in cfg["visual"]["ilustracoes"].items():
        if arq and not (RAIZ / arq).exists():
            erros.append(f"visual.ilustracoes.{k}: não achei o arquivo {arq}")
    if cfg["ia"]["esforco"] not in ("low", "medium", "high", "xhigh", "max"):
        erros.append("ia.esforco deve ser low, medium ou high")
    return erros


def main() -> None:
    cfg = carregar()
    j = cfg["jornal"]
    print(f"Jornal: {j['nome']}  ({j['lema']})")
    print(f"Leitor: {cfg['leitor'].get('nome', '?')}  ·  Fuso: {j['fuso_horario']}")
    print("Seções:")
    for s in cfg["secoes"]:
        dias = ", ".join(s.get("dias") or []) or "todo dia"
        print(f"  - {s.get('titulo')}  [{dias}]  {len(s.get('feeds') or [])} feed(s)")
    ent = [k for k in ("kindle", "email", "site") if cfg["entrega"][k]]
    print(f"Entrega: {', '.join(ent) or 'nenhuma (só gera os arquivos)'}")
    print(f"IA: {cfg['ia']['modelo']}, esforço {cfg['ia']['esforco']}, "
          f"busca na web {'ligada' if cfg['ia']['pesquisar_na_web'] else 'desligada'}")
    erros = problemas(cfg)
    if erros:
        print("\nPROBLEMAS ENCONTRADOS:")
        for e in erros:
            print(f"  ✗ {e}")
        sys.exit(1)
    print("\nConfiguração OK ✓")


if __name__ == "__main__":
    main()
