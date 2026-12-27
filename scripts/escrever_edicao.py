# Aurora Gazette · Copyright (c) 2026 Bru Z. · https://github.com/bru-z/aurora-gazette
# SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0
"""Escreve a edição do dia com o Claude, a partir do meu-jornal.yaml e dos feeds RSS.

Uso:
    python scripts/escrever_edicao.py                 # escreve edicoes/AAAA-MM-DD.md de hoje
    python scripts/escrever_edicao.py --data 2027-01-04
    python scripts/escrever_edicao.py --instrucoes    # só mostra as instruções (caminho "rotina")

Precisa do segredo ANTHROPIC_API_KEY (caminho "API" do tutorial). Com --instrucoes, não
chama a API: imprime o texto completo que a IA deve seguir, com as notícias dos feeds,
para uma rotina do Claude (caminho "assinatura") ler e escrever a edição ela mesma.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import sys
from pathlib import Path

import coletar_feeds
import config
import conferir

RAIZ = config.RAIZ
EDICOES = RAIZ / "edicoes"

# ---------------------------------------------------------------- instruções

def edicoes_recentes(data: dt.date, quantas: int = 7) -> list[Path]:
    todas = sorted(p for p in EDICOES.glob("[0-9][0-9][0-9][0-9]-[0-9][0-9]-[0-9][0-9].md")
                   if p.stem < data.isoformat())
    return todas[-quantas:]


def resumo_recentes(data: dt.date, cfg: dict) -> str:
    """Só os títulos das edições recentes: basta para não repetir assunto e gasta pouco."""
    partes = []
    for p in edicoes_recentes(data):
        titulos = [l[3:].strip() for l in p.read_text(encoding="utf-8").splitlines()
                   if l.startswith("## ")]
        if titulos:
            partes.append(f"{p.stem}: " + " | ".join(titulos))
    vazio = "(no previous editions yet)" if cfg["lingua"] == "en" else "(ainda não há edições anteriores)"
    return "\n".join(partes) or vazio


def texto_das_secoes(cfg: dict, data: dt.date) -> str:
    linhas = []
    for i, s in enumerate(config.secoes_do_dia(cfg, data), 1):
        linhas.append(f"{i}. `# {s['titulo']}`: {str(s.get('o_que_entra', '')).strip()}")
        if s.get("sites"):
            rotulo = "Pages to check" if cfg["lingua"] == "en" else "Páginas para consultar"
            linhas.append(f"   {rotulo}: " + ", ".join(s["sites"]))
    return "\n".join(linhas)


PROMPT = {
    "pt": {
        "regras": "regras.md", "tom": "claro e sóbrio", "pesadas": "use bom senso, sem sensacionalismo",
        "tempo": "15 minutos", "leitor": "O leitor", "nada_gosta": "- (não informado)",
        "nada_evita": "- (nada em especial)", "sem_feeds":
            "(nenhuma notícia veio dos feeds hoje: procure nas fontes de cada seção ou na web)",
        "system": """Você é o editor do jornal pessoal "{nome}", feito todo dia para uma pessoa só.
Seu trabalho é escolher, conferir e resumir as notícias e escrever as seções do dia, num
arquivo Markdown que depois vira um EPUB para o Kindle, um e-mail e uma página na web.

## Quem vai ler

{leitor}. {sobre}

Gosta de:
{gosta}

Deixe de fora:
{evita}

{regras}""",
        "com_frase": "\n\nFrase do dia na capa: {frase}.",
        "sem_frase": "\n\nEsta edição não tem frase do dia.",
        "usuario": """Hoje é {dia}, {data} ({fuso}).

## Seções de hoje, nesta ordem

{secoes}

## Notícias recentes dos feeds RSS, por seção

{noticias}

## O que já saiu nas últimas edições (não repita)

{recentes}

Escreva agora a edição completa de hoje. Responda **só com o conteúdo do arquivo**,
começando pela linha `---` do cabeçalho, sem comentários antes ou depois.
Use `data: {data}`.""",
    },
    "en": {
        "regras": "rules.en.md", "tom": "clear and sober", "pesadas": "use good judgment, no sensationalism",
        "tempo": "15 minutes", "leitor": "The reader", "nada_gosta": "- (not given)",
        "nada_evita": "- (nothing in particular)", "sem_feeds":
            "(no stories came from the feeds today: look at each section's sources or on the web)",
        "system": """You are the editor of "{nome}", a personal newspaper made every day for one person.
Your job is to choose, check and summarize the news and write today's sections, in a
Markdown file that then becomes an EPUB for the Kindle, an email and a web page.

## Who will read it

{leitor}. {sobre}

Likes:
{gosta}

Leave out:
{evita}

{regras}""",
        "com_frase": "\n\nQuote of the day on the front page: {frase}.",
        "sem_frase": "\n\nThis edition has no quote of the day.",
        "usuario": """Today is {dia}, {data} ({fuso}).

## Today's sections, in this order

{secoes}

## Recent stories from the RSS feeds, by section

{noticias}

## What ran in recent editions (do not repeat)

{recentes}

Now write today's full edition. Reply **with the file content only**, starting with the
`---` line of the header, with no comments before or after.
Use `data: {data}`.""",
    },
}


def instrucoes(cfg: dict, data: dt.date, coleta: dict) -> tuple[str, str]:
    """Devolve (system, mensagem do usuário), na língua do jornal."""
    j, leitor = cfg["jornal"], cfg["leitor"]
    P = PROMPT[cfg["lingua"]]
    regras = (RAIZ / "prompts" / P["regras"]).read_text(encoding="utf-8")
    for chave, valor in {
        "idioma": j["idioma"],
        "tom": leitor.get("tom", P["tom"]),
        "noticias_pesadas": str(leitor.get("noticias_pesadas", P["pesadas"])).strip(),
        "tempo_de_leitura": leitor.get("tempo_de_leitura", P["tempo"]),
        "imagens_das_materias": cfg["visual"]["imagens_das_materias"].strip(),
    }.items():
        regras = regras.replace("{" + chave + "}", str(valor))
    gosta = "\n".join(f"- {g}" for g in leitor.get("gosta_de") or []) or P["nada_gosta"]
    evita = "\n".join(f"- {g}" for g in leitor.get("evitar") or []) or P["nada_evita"]
    system = P["system"]
    for chave, valor in {"nome": j["nome"], "leitor": leitor.get("nome", P["leitor"]),
                         "sobre": str(leitor.get("sobre", "")).strip(), "gosta": gosta,
                         "evita": evita}.items():
        system = system.replace("{" + chave + "}", str(valor))
    system = system.replace("{regras}", regras)
    frase = cfg.get("frase_do_dia")
    system += P["com_frase"].replace("{frase}", str(frase)) if frase else P["sem_frase"]

    noticias = json.dumps(coleta, ensure_ascii=False, indent=1) if coleta else P["sem_feeds"]
    dias = config.TEXTOS[cfg["lingua"]]["dias"]
    usuario = P["usuario"]
    for chave, valor in {"dia": dias[data.weekday()], "data": data.isoformat(),
                         "fuso": j["fuso_horario"], "secoes": texto_das_secoes(cfg, data),
                         "noticias": noticias, "recentes": resumo_recentes(data, cfg)}.items():
        usuario = usuario.replace("{" + chave + "}", valor)
    return system, usuario


# ---------------------------------------------------------------- Claude

def parar(cfg: dict, pt: str, en: str) -> None:
    """Termina com erro, na língua do jornal, sem salvar nada."""
    sys.exit("::error::" + (en if cfg["lingua"] == "en" else pt))


def escrever_com_claude(cfg: dict, system: str, usuario: str) -> str:
    import anthropic

    ia = cfg["ia"]
    client = anthropic.Anthropic()  # lê ANTHROPIC_API_KEY do ambiente
    tools = []
    if ia.get("pesquisar_na_web"):
        tools.append({"type": "web_search_20260318", "name": "web_search",
                      "max_uses": int(ia.get("max_pesquisas", 8))})
    mensagens = [{"role": "user", "content": usuario}]
    textos: list[str] = []
    motivo = None
    for _ in range(6):  # a busca na web pode pausar a resposta; continuamos de onde parou
        with client.beta.messages.stream(
            model=ia["modelo"],
            max_tokens=64000,
            system=system,
            messages=mensagens,
            tools=tools,
            thinking={"type": "adaptive"},
            output_config={"effort": ia.get("esforco", "medium")},
            betas=["server-side-fallback-2026-07-01"],
            fallbacks="default",
        ) as stream:
            resposta = stream.get_final_message()
        textos += [b.text for b in resposta.content if b.type == "text"]
        uso = resposta.usage
        print(f"  tokens: entrada {uso.input_tokens}, saída {uso.output_tokens} "
              f"({resposta.stop_reason})")
        motivo = resposta.stop_reason
        if motivo != "pause_turn":
            break
        mensagens.append({"role": "assistant", "content": resposta.content})
    # Só vale se a IA terminou de verdade: uma edição pela metade não é salva nem enviada.
    if motivo == "refusal":
        parar(cfg, "A IA recusou escrever a edição. Revise o meu-jornal.yaml e tente de novo.",
              "The AI refused to write the edition. Review my-newspaper.yaml and try again.")
    if motivo == "max_tokens":
        parar(cfg, "A edição ficou grande demais e a IA parou no meio; nada foi salvo. Diminua o "
                   "'tempo_de_leitura' ou o número de seções no meu-jornal.yaml.",
              "The edition got too long and the AI stopped halfway; nothing was saved. Lower "
              "'reading_time' or the number of sections in my-newspaper.yaml.")
    if motivo not in ("end_turn", "stop_sequence"):
        parar(cfg, f"A IA não terminou a edição ({motivo}); nada foi salvo. Rode de novo; se repetir, "
                   "diminua o 'max_pesquisas' no meu-jornal.yaml.",
              f"The AI did not finish the edition ({motivo}); nothing was saved. Run it again; if it "
              "keeps happening, lower 'max_searches' in my-newspaper.yaml.")
    return "".join(textos)


def arrumar(cfg: dict, texto: str, data: dt.date) -> str:
    """Tira o que a IA às vezes põe em volta do arquivo, acerta a data e confere se está completo."""
    achou = re.search(r"(?m)^---[ \t]*\n(?=(?:data|manchete):)", texto)
    if not achou:
        parar(cfg, "A resposta da IA veio sem o cabeçalho '---'; nada foi salvo. Tente rodar de novo.",
              "The AI's reply came without the '---' header; nothing was saved. Try running it again.")
    texto = texto[achou.start():].strip() + "\n"
    if len(re.findall(r"(?m)^\s*```", texto)) % 2:  # sobrou o fim de um bloco de código
        texto = re.sub(r"\n\s*```\s*\Z", "\n", texto)
    partes = conferir.separar(texto)
    if partes:
        cabecalho, certa = partes[0], f"data: {data.isoformat()}"
        if re.search(r"(?m)^data:", cabecalho):
            novo = re.sub(r"(?m)^data:.*$", certa, cabecalho, count=1)
        else:
            novo = f"{certa}\n{cabecalho}"
        texto = f"---\n{novo}\n---\n{partes[1]}"
    erros = conferir.problemas(texto, cfg["lingua"] == "en", data)
    if erros:
        parar(cfg, "A edição veio com problema e não foi salva: " + "; ".join(erros),
              "The edition has a problem and was not saved: " + "; ".join(erros))
    return texto


# ---------------------------------------------------------------- main

def main() -> None:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--data", help="AAAA-MM-DD (padrão: hoje no fuso do jornal)")
    p.add_argument("--instrucoes", action="store_true", help="só imprime as instruções")
    p.add_argument("--coleta", help="usar um coleta.json já baixado")
    p.add_argument("--forcar", action="store_true", help="reescreve se a edição já existe")
    a = p.parse_args()

    cfg = config.carregar()
    erros = config.problemas(cfg)
    if erros:
        sys.exit("Arrume o meu-jornal.yaml antes:\n  " + "\n  ".join(erros))
    try:
        data = config.ler_data(a.data) if a.data else config.hoje(cfg)
    except ValueError:
        parar(cfg, f"A data precisa ser ano-mês-dia, como 2027-01-04 (veio: {a.data}).",
              f"The date must be year-month-day, like 2027-01-04 (got: {a.data}).")
    destino = EDICOES / f"{data.isoformat()}.md"
    if destino.exists() and not a.forcar and not a.instrucoes:
        print(f"Edition {destino.name} already exists." if cfg["lingua"] == "en"
              else f"A edição {destino.name} já existe; nada a fazer.")
        return

    if a.coleta:
        coleta = json.loads(Path(a.coleta).read_text(encoding="utf-8"))
    else:
        print("Lendo os feeds...", file=sys.stderr)
        coleta = coletar_feeds.coletar(cfg)
    system, usuario = instrucoes(cfg, data, coleta)

    if a.instrucoes:
        print(system + "\n\n---------------------------------------------\n\n" + usuario)
        alvo = f"edicoes/{data.isoformat()}.md"
        print(f"\nSave the result to {alvo}" if cfg["lingua"] == "en" else f"\nSalve o resultado em {alvo}")
        return

    modelo = str(cfg["ia"]["modelo"])
    if not modelo.startswith("claude"):
        sys.exit(f"'{modelo}' is not a Claude model. The automatic path only works with Claude; "
                 "for another AI, see path C in TUTORIAL.en.md." if cfg["lingua"] == "en" else
                 f"'{modelo}' não é um modelo do Claude. O caminho automático só funciona com o Claude; "
                 "para usar outra IA, veja o caminho C no TUTORIAL.md.")
    print(f"Escrevendo a edição de {data.isoformat()} com {modelo}...")
    texto = arrumar(cfg, escrever_com_claude(cfg, system, usuario), data)
    EDICOES.mkdir(exist_ok=True)
    destino.write_text(texto, encoding="utf-8")
    print(f"Saved: {destino.relative_to(RAIZ)}" if cfg["lingua"] == "en"
          else f"Edição salva: {destino.relative_to(RAIZ)}")


if __name__ == "__main__":
    main()
