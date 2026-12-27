# Aurora Gazette · Copyright (c) 2026 Bru Z. · https://github.com/bru-z/aurora-gazette
# SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0
"""Monta a versão em HTML do jornal: para o corpo do e-mail e para o site.

Uso:
    python scripts/montar_html.py email edicoes/2027-01-04.md -o saida/   # saida/AAAA-MM-DD.html
    python scripts/montar_html.py site -o site/                           # site com todas as edições

No e-mail, o cabeçalho com o nome do jornal vai como imagem embutida (cid:cabecalho).
As imagens das matérias ficam com o endereço original (o leitor de e-mail baixa na hora).
"""
from __future__ import annotations

import argparse
import html
import shutil
import subprocess
from pathlib import Path

import conferir
import montar_epub as m

RAIZ = m.RAIZ
CSS_WEB = RAIZ / "estilo" / "web.css"


def css_das_fontes(site: bool) -> str:
    """No site, a fonte das seções escolhida no meu-jornal.yaml. No e-mail, a maioria dos
    leitores ignora fontes de fora, então fica a serifada padrão."""
    escolha = m.VISUAL["fonte_das_secoes"]
    if not site or escolha == "classica":
        return ""
    arquivo = m.ARQUIVO_DA_FONTE[escolha]
    return (f'@font-face {{ font-family: "Escolhida"; src: url("fontes/{arquivo}"); }}\n'
            'h1 { font-family: "Escolhida", Georgia, serif; font-weight: normal; '
            'font-variant: normal; font-size: 34px; }\n')


def corpo_em_html(corpo: str) -> tuple[str, list[tuple[str, str]]]:
    secoes, linhas = [], []
    antes_eram_artigos = False
    for linha in corpo.splitlines():
        if linha.startswith("## "):
            if antes_eram_artigos:  # linha fina entre as matérias, como no Kindle
                linhas += ["", "---", ""]
            antes_eram_artigos = True
        if linha.startswith("# "):
            antes_eram_artigos = False
            titulo = linha[2:].split("{")[0].strip()
            ident = "sec-" + m.slug(titulo)
            secoes.append((titulo, ident))
            linha = f"# {titulo} {{#{ident}}}"
        elif linha.strip() in ("::: em-cartaz", "::: {.em-cartaz}"):
            linhas += ["::: em-cartaz", "", "::: em-cartaz-titulo", m.TX["em_cartaz"], ":::", ""]
            continue
        linhas.append(linha)
    r = subprocess.run(["pandoc", "--from", "markdown+ascii_identifiers", "--to", "html5",
                        "--lua-filter", str(m.LIMPEZA)],
                       input="\n".join(linhas), capture_output=True, text=True, check=True)
    return r.stdout, secoes


def capa_html(meta: dict, secoes, cabecalho_src: str | None, link_secoes: bool = True) -> str:
    e = html.escape
    partes = [f'<div class="lema">{e(m.LEMA)}</div>']
    if cabecalho_src:
        partes.append(f'<div class="cabecalho"><img src="{cabecalho_src}" alt="{e(m.NOME)}"></div>')
    else:
        partes.append(f'<div class="nome-texto">{e(m.NOME)}</div>')
    partes.append(f'<div class="dataline">{e(m.linha_da_data(meta["data"]))}</div>')
    partes.append(f'<div class="manchete">{e(str(meta["manchete"]))}</div>')
    if meta.get("linha_fina"):
        partes.append(f'<div class="linha-fina-capa">{e(str(meta["linha_fina"]))}</div>')
    if meta.get("chamadas"):
        itens = "".join(f"<li>{e(str(c))}</li>" for c in meta["chamadas"][:3])
        partes.append(f'<div class="chamadas"><ul>{itens}</ul></div>')
    frase = meta.get("frase_do_dia") or meta.get("frase_estoica") or {}
    if frase.get("texto"):
        autor = f'<div class="autor">— {e(str(frase["autor"]))}</div>' if frase.get("autor") else ""
        partes.append(f'<div class="frase">“{e(str(frase["texto"]))}”{autor}</div>')
    if secoes:
        if link_secoes:
            itens = "".join(f'<li><a href="#{i}">{e(t)}</a></li>' for t, i in secoes)
        else:
            itens = "".join(f"<li>{e(t)}</li>" for t, _ in secoes)
        partes.append(f'<div class="sumario"><div class="sumario-titulo">{m.TX["nesta_edicao"]}</div>'
                      f"<ul>{itens}</ul></div>")
    return "\n".join(partes)


def pagina(titulo: str, miolo: str, extra_css: str = "") -> str:
    css = CSS_WEB.read_text(encoding="utf-8")
    return f"""<!DOCTYPE html>
<html lang="{m.TX['lang']}"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(titulo)}</title>
<style>{extra_css}{css}</style></head>
<body><div class="pagina">
{miolo}
</div></body></html>
"""


def edicao_html(caminho: Path, cabecalho_src: str | None, rodape: str = "",
                link_secoes: bool = True, extra_css: str = "") -> tuple[str, dict]:
    meta, corpo = m.ler_edicao(caminho)
    miolo, secoes = corpo_em_html(corpo)
    titulo = f"{m.NOME}, {m.data_curta(meta['data'])}"
    conteudo = (capa_html(meta, secoes, cabecalho_src, link_secoes) + "\n" + miolo
                + f'\n<div class="fim">{m.TX["fim"]}</div>' + rodape)
    return pagina(titulo, conteudo, extra_css), meta


def cabecalho_png(destino: Path) -> None:
    m.imagem_cabecalho(1500, 300).save(destino, "PNG", optimize=True)


def montar_email(caminho: Path, pasta: Path) -> Path:
    """HTML do e-mail + cabecalho.png ao lado (o enviar.py embute como cid:cabecalho).
    Os links do sumário ficam sem âncora: o Gmail no celular não pula para elas."""
    pasta.mkdir(parents=True, exist_ok=True)
    texto, meta = edicao_html(caminho, "cid:cabecalho", link_secoes=False)
    destino = pasta / f"{meta['data'].isoformat()}.html"
    destino.write_text(texto, encoding="utf-8")
    cabecalho_png(pasta / "cabecalho.png")
    print(f"HTML do e-mail pronto: {destino}")
    return destino


def montar_site(pasta: Path) -> None:
    """Uma página por edição e uma página inicial com a lista, a mais nova em cima."""
    pasta.mkdir(parents=True, exist_ok=True)
    (pasta / "fontes").mkdir(exist_ok=True)
    for f in set(m.ARQUIVO_DA_FONTE.values()):
        shutil.copy(m.FONTES / f, pasta / "fontes" / f)
    FONTES_SITE = css_das_fontes(site=True)
    cabecalho_png(pasta / "cabecalho.png")
    edicoes = sorted((RAIZ / "edicoes").glob("[0-9][0-9][0-9][0-9]-[0-9][0-9]-[0-9][0-9].md"),
                     reverse=True)
    itens = []
    en = m.CFG["lingua"] == "en"
    voltar = f'<div class="rodape"><a href="index.html">{m.TX["todas"]}</a></div>'
    for p in edicoes:
        erros = conferir.problemas(p.read_text(encoding="utf-8"), en)
        if erros:  # uma edição com problema não pode derrubar o site inteiro
            m.aviso(f"{p.name}: " + ("left out of the site: " if en else "ficou fora do site: ") + "; ".join(erros))
            continue
        texto, meta = edicao_html(p, "cabecalho.png", voltar, extra_css=FONTES_SITE)
        (pasta / f"{p.stem}.html").write_text(texto, encoding="utf-8")
        itens.append(f'<li><div class="data">{html.escape(m.linha_da_data(meta["data"]))}</div>'
                     f'<a href="{p.stem}.html">{html.escape(str(meta["manchete"]))}</a></li>')
    miolo = (f'<div class="lema">{html.escape(m.LEMA)}</div>'
             '<div class="cabecalho"><img src="cabecalho.png" alt=""></div>'
             f'<h1>{m.TX["edicoes"]}</h1><ul class="lista">' + "".join(itens) + "</ul>")
    (pasta / "index.html").write_text(pagina(m.NOME, miolo, FONTES_SITE), encoding="utf-8")
    print(f"Site pronto em {pasta}/ ({len(itens)} edições)")


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("modo", choices=["email", "site"])
    p.add_argument("edicao", nargs="?", type=Path)
    p.add_argument("-o", "--saida", type=Path, default=Path("saida"))
    a = p.parse_args()
    if a.modo == "email":
        if not a.edicao:
            p.error("informe o arquivo da edição")
        montar_email(a.edicao, a.saida)
    else:
        montar_site(a.saida)


if __name__ == "__main__":
    main()
