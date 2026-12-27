# Aurora Gazette · Copyright (c) 2026 Bru Z. · https://github.com/bru-z/aurora-gazette
# SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0
"""Lê a configuração do jornal e confere se está tudo certo.
Reads the newspaper settings and checks them.

A configuração fica em `meu-jornal.yaml` (português) ou `my-newspaper.yaml` (English).
Se os dois existirem, vale o `meu-jornal.yaml`: quem vai usar em inglês apaga ele.
If both exist, `meu-jornal.yaml` wins: English users delete it.

Rodar sozinho (`python scripts/config.py`) mostra um resumo e aponta erros de digitação.
Run it alone to see a summary and catch typos.
"""
from __future__ import annotations

import datetime as dt
import json
import re
import sys
from pathlib import Path
from urllib.parse import urlsplit
from zoneinfo import ZoneInfo

import yaml

RAIZ = Path(__file__).resolve().parent.parent
ARQUIVOS = [RAIZ / "meu-jornal.yaml", RAIZ / "my-newspaper.yaml"]

DIAS_CURTOS = ["seg", "ter", "qua", "qui", "sex", "sab", "dom"]
DAYS_SHORT = ["mon", "tue", "wed", "thu", "fri", "sat", "sun"]
FONTES = ["classica", "gotica", "cursiva"]
ESFORCOS = ["low", "medium", "high", "xhigh", "max"]

# Chaves em inglês do my-newspaper.yaml -> chaves internas (em português)
ALIASES = {
    "newspaper": "jornal", "name": "nome", "motto": "lema", "city": "cidade",
    "timezone": "fuso_horario", "first_edition": "primeira_edicao", "language": "idioma",
    "reader": "leitor", "about": "sobre", "likes": "gosta_de", "avoid": "evitar",
    "heavy_news": "noticias_pesadas", "tone": "tom", "reading_time": "tempo_de_leitura",
    "sections": "secoes", "title": "titulo", "what_goes_in": "o_que_entra", "days": "dias",
    "illustration": "ilustracao", "quote_of_the_day": "frase_do_dia",
    "ai": "ia", "model": "modelo", "effort": "esforco", "web_search": "pesquisar_na_web",
    "max_searches": "max_pesquisas", "items_per_feed": "noticias_por_feed",
    "delivery": "entrega", "epub_in_email": "epub_no_email",
    "look": "visual", "title_font": "fonte_do_nome", "section_font": "fonte_das_secoes",
    "story_images": "imagens_das_materias",
    "illustrations": "ilustracoes", "header": "cabecalho", "cover": "capa",
    "divider": "divisoria", "end": "fim",
}
VALORES = {"classic": "classica", "blackletter": "gotica", "script": "cursiva",
           **dict(zip(DAYS_SHORT, DIAS_CURTOS))}

# Textos que aparecem no jornal, nas duas línguas
TEXTOS = {
    "pt": {
        "dias": ["segunda-feira", "terça-feira", "quarta-feira", "quinta-feira",
                 "sexta-feira", "sábado", "domingo"],
        "meses": ["janeiro", "fevereiro", "março", "abril", "maio", "junho", "julho",
                  "agosto", "setembro", "outubro", "novembro", "dezembro"],
        "edicao_n": "Edição nº {n}", "nesta_edicao": "Nesta edição", "em_cartaz": "Em cartaz",
        "fim": "Fim da edição. Até amanhã.", "sumario": "Sumário", "lang": "pt-BR",
        "edicoes": "Edições", "todas": "← Todas as edições", "capa": "Primeira página",
    },
    "en": {
        "dias": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"],
        "meses": ["January", "February", "March", "April", "May", "June", "July",
                  "August", "September", "October", "November", "December"],
        "edicao_n": "Edition No. {n}", "nesta_edicao": "In this edition", "em_cartaz": "What's on",
        "fim": "End of edition. See you tomorrow.", "sumario": "Contents", "lang": "en",
        "edicoes": "Editions", "todas": "← All editions", "capa": "Front page",
    },
}


def traduzir_chaves(x):
    if isinstance(x, dict):
        return {ALIASES.get(k, k): traduzir_chaves(v) for k, v in x.items()}
    if isinstance(x, list):
        return [traduzir_chaves(v) for v in x]
    if isinstance(x, str) and x in VALORES:
        return VALORES[x]
    return x


def arquivo() -> Path:
    for a in ARQUIVOS:
        if a.exists():
            return a
    sys.exit("Não achei o meu-jornal.yaml / Could not find my-newspaper.yaml")


def lingua_de(idioma: str) -> str:
    t = (idioma or "").strip().lower()
    return "en" if t.startswith(("en", "ingl")) else "pt"


def ler_data(valor) -> dt.date:
    """Aceita 2027-01-04, com ou sem aspas. Qualquer outra coisa é ValueError."""
    if isinstance(valor, dt.datetime):
        return valor.date()
    if isinstance(valor, dt.date):
        return valor
    return dt.datetime.strptime(str(valor).strip(), "%Y-%m-%d").date()


def carregar(caminho: Path | None = None) -> dict:
    caminho = caminho or arquivo()
    try:
        cfg = yaml.safe_load(caminho.read_text(encoding="utf-8")) or {}
    except ValueError as erro:  # uma data que não existe, como 2027-02-30
        sys.exit(f"Data impossível em / Impossible date in {caminho.name}: {erro}\n"
                 "Use ano-mês-dia / Use year-month-day: 2027-01-04")
    except yaml.YAMLError as erro:
        sys.exit(f"Erro de digitação / Typo in {caminho.name}:\n{erro}\n"
                 "Dica: confira os espaços no começo da linha e dois-pontos sem aspas.\n"
                 "Tip: check the spaces at the start of the line and colons without quotes.")
    cfg = traduzir_chaves(cfg)
    ingles = caminho.name == "my-newspaper.yaml"
    j = cfg.setdefault("jornal", {})
    j.setdefault("idioma", "English" if ingles else "português do Brasil")
    cfg["lingua"] = lingua_de(j["idioma"])
    en = cfg["lingua"] == "en"
    j.setdefault("nome", "My Newspaper" if en else "Meu Jornal")
    j.setdefault("lema", "News · Ideas · Culture" if en else "Notícias · Ideias · Cultura")
    j.setdefault("cidade", "")
    j.setdefault("fuso_horario", "America/New_York" if en else "America/Sao_Paulo")
    cfg.setdefault("leitor", {})
    cfg.setdefault("secoes", [])
    ia = cfg.setdefault("ia", {})
    ia.setdefault("modelo", "claude-opus-5-6")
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
    # Imagens dentro das matérias: um pedido em texto livre, ou "nenhuma". Sem nada, "algumas".
    pedido = v.get("imagens_das_materias")
    if pedido is False:
        pedido = "none" if en else "nenhuma"
    if pedido in (None, "", True):
        pedido = "some, when they help" if en else "algumas, quando ajudarem"
    v["imagens_das_materias"] = pedido
    v["ilustracoes"] = {k: (v.get("ilustracoes") or {}).get(k) or ""
                        for k in ("cabecalho", "capa", "fim", "divisoria")}
    cfg["arquivo"] = caminho.name
    return cfg


def textos(cfg: dict) -> dict:
    return TEXTOS[cfg["lingua"]]


def hoje(cfg: dict) -> dt.date:
    return dt.datetime.now(ZoneInfo(cfg["jornal"]["fuso_horario"])).date()


def ler_cabecalho(texto: str) -> dict:
    """Lê o cabeçalho YAML de uma edição. As IAs costumam esquecer as aspas em textos com
    dois-pontos ("Vênus de Milo: o que observar"), que o YAML entenderia errado; pomos aqui."""
    linhas = []
    for linha in texto.splitlines():
        m = re.match(r"^(\s*(?:-|manchete:|linha_fina:|texto:|autor:)\s+)([^\s\"'\[{|>&*!#].*?)\s*$", linha)
        if m and re.search(r":(\s|$)", m.group(2)):
            linha = m.group(1) + json.dumps(m.group(2), ensure_ascii=False)
        linhas.append(linha)
    return yaml.safe_load("\n".join(linhas)) or {}


def secoes_do_dia(cfg: dict, data: dt.date) -> list[dict]:
    dia = DIAS_CURTOS[data.weekday()]
    return [s for s in cfg["secoes"] if not s.get("dias") or dia in s["dias"]]


def dominios(cfg: dict) -> list[str]:
    """Os sites dos feeds e das páginas das seções, para liberar na rede da tarefa agendada."""
    achados = []
    for s in cfg["secoes"]:
        if isinstance(s, dict):
            for url in [*(s.get("feeds") or []), *(s.get("sites") or [])]:
                dominio = urlsplit(str(url)).hostname
                if dominio and dominio not in achados:
                    achados.append(dominio)
    return achados


def problemas(cfg: dict) -> list[str]:
    en = cfg["lingua"] == "en"
    erros = []

    def erro(pt: str, ing: str) -> None:
        erros.append(ing if en else pt)

    try:
        ZoneInfo(cfg["jornal"]["fuso_horario"])
    except Exception:  # noqa: BLE001
        tz = cfg["jornal"]["fuso_horario"]
        erro(f"fuso_horario desconhecido: {tz}", f"unknown timezone: {tz}")
    if not cfg["secoes"]:
        erro("nenhuma seção em 'secoes'", "no sections under 'sections'")
    dias_validos = ", ".join(DAYS_SHORT if en else DIAS_CURTOS)
    for i, s in enumerate(cfg["secoes"], 1):
        if not isinstance(s, dict) or not s.get("titulo"):
            erro(f"a seção nº {i} está sem 'titulo'", f"section #{i} has no 'title'")
            continue
        t = s["titulo"]
        for d in s.get("dias") or []:
            if d not in DIAS_CURTOS:
                erro(f"seção '{t}': dia '{d}' inválido (use {dias_validos})",
                     f"section '{t}': invalid day '{d}' (use {dias_validos})")
        if s.get("ilustracao") and not (RAIZ / str(s["ilustracao"])).exists():
            erro(f"seção '{t}': não achei a ilustração {s['ilustracao']}",
                 f"section '{t}': illustration not found: {s['ilustracao']}")
        for f in s.get("feeds") or []:
            if not str(f).startswith("http"):
                erro(f"seção '{t}': feed sem http: {f}", f"section '{t}': feed without http: {f}")
    for k in ("fonte_do_nome", "fonte_das_secoes"):
        if cfg["visual"][k] not in FONTES:
            erro(f"visual.{k} deve ser classica, gotica ou cursiva",
                 "look fonts must be classic, blackletter or script")
    if not isinstance(cfg["visual"]["imagens_das_materias"], str):
        erro("visual.imagens_das_materias deve ser um texto entre aspas",
             "look.story_images must be text in quotes")
    for k, arq in cfg["visual"]["ilustracoes"].items():
        if arq and not (RAIZ / arq).exists():
            erro(f"visual.ilustracoes.{k}: não achei o arquivo {arq}",
                 f"look.illustrations: file not found: {arq}")
    if cfg["jornal"].get("primeira_edicao"):
        valor = cfg["jornal"]["primeira_edicao"]
        try:
            ler_data(valor)
        except ValueError:
            erro(f"jornal.primeira_edicao precisa ser ano-mês-dia, como 2027-01-04 (está: {valor})",
                 f"newspaper.first_edition must be year-month-day, like 2027-01-04 (it is: {valor})")
    if cfg["ia"]["esforco"] not in ESFORCOS:
        erro(f"ia.esforco deve ser um destes: {', '.join(ESFORCOS)}",
             f"ai.effort must be one of: {', '.join(ESFORCOS)}")
    return erros


def main() -> None:
    cfg = carregar()
    en = cfg["lingua"] == "en"
    j = cfg["jornal"]
    dias = DAYS_SHORT if en else DIAS_CURTOS
    print(f"{'Settings file' if en else 'Arquivo'}: {cfg['arquivo']}")
    print(f"{'Newspaper' if en else 'Jornal'}: {j['nome']}  ({j['lema']})  ·  {j['idioma']}")
    print(f"{'Reader' if en else 'Leitor'}: {cfg['leitor'].get('nome', '?')}  ·  "
          f"{'Timezone' if en else 'Fuso'}: {j['fuso_horario']}")
    print("Sections:" if en else "Seções:")
    for s in cfg["secoes"]:
        quando = ", ".join(dias[DIAS_CURTOS.index(d)] if d in DIAS_CURTOS else d
                           for d in s.get("dias") or []) or ("every day" if en else "todo dia")
        print(f"  - {s.get('titulo')}  [{quando}]  {len(s.get('feeds') or [])} feed(s)")
    ent = [k for k in ("kindle", "email", "site") if cfg["entrega"][k]]
    nada = "none (files only)" if en else "nenhuma (só gera os arquivos)"
    print(f"{'Delivery' if en else 'Entrega'}: {', '.join(ent) or nada}")
    print(f"AI/IA: {cfg['ia']['modelo']}, effort {cfg['ia']['esforco']}, "
          f"web search {'on' if cfg['ia']['pesquisar_na_web'] else 'off'}")
    if dominios(cfg):
        print("Sites to allow in the scheduled task's network (path B only):" if en else
              "Sites para liberar na rede da tarefa agendada (só no caminho B):")
        for d in dominios(cfg):
            print(f"  {d}")
    erros = problemas(cfg)
    if erros:
        print("\nPROBLEMS FOUND:" if en else "\nPROBLEMAS ENCONTRADOS:")
        for e in erros:
            print(f"  ✗ {e}")
        sys.exit(1)
    print("\nSettings OK ✓" if en else "\nConfiguração OK ✓")


if __name__ == "__main__":
    main()
