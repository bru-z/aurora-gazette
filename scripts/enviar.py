# Aurora Gazette · Copyright (c) 2026 Bru Z. · https://github.com/bru-z/aurora-gazette
# SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0
"""Envia o jornal por e-mail: o EPUB para o Kindle e/ou a versão HTML para ler no celular.

Uso:
    python scripts/enviar.py kindle saida/*.epub
    python scripts/enviar.py email saida/2027-01-04.html [--anexo saida/arquivo.epub]

Lê do ambiente (segredos do repositório no GitHub; entre parênteses, o nome em inglês,
que também funciona):
    GMAIL_USUARIO    (GMAIL_USER) o Gmail que envia
    GMAIL_SENHA_APP  (GMAIL_APP_PASSWORD) a senha de app desse Gmail (não é a senha normal)
    KINDLE_EMAIL     o endereço Send to Kindle (termina em @kindle.com)
    EMAIL_DESTINO    (EMAIL_TO) para onde vai o jornal por e-mail (pode ser mais de um, separados por vírgula)
    SMTP_SERVIDOR    (SMTP_SERVER) opcional, para quem não usa Gmail (ex.: smtp.office365.com:587)

Se um segredo necessário não estiver configurado, o script avisa e não envia nada.
"""
from __future__ import annotations

import argparse
import os
import re
import smtplib
import ssl
import sys
from email.message import EmailMessage
from email.utils import make_msgid
from pathlib import Path

import config

EN = config.carregar()["lingua"] == "en"


# Nomes dos segredos em português e o equivalente em inglês (qualquer um serve)
SINONIMOS = {"GMAIL_USUARIO": "GMAIL_USER", "GMAIL_SENHA_APP": "GMAIL_APP_PASSWORD",
             "EMAIL_DESTINO": "EMAIL_TO", "SMTP_SERVIDOR": "SMTP_SERVER"}


def env(nome: str) -> str:
    valor = os.environ.get(nome, "").strip()
    if not valor and nome in SINONIMOS:
        valor = os.environ.get(SINONIMOS[nome], "").strip()
    return valor


def conectar() -> smtplib.SMTP:
    usuario, senha = env("GMAIL_USUARIO"), env("GMAIL_SENHA_APP").replace(" ", "")
    servidor = env("SMTP_SERVIDOR") or "smtp.gmail.com:465"
    host, _, porta = servidor.partition(":")
    porta = int(porta or 465)
    contexto = ssl.create_default_context()
    if porta == 465:
        smtp = smtplib.SMTP_SSL(host, porta, context=contexto, timeout=60)
    else:
        smtp = smtplib.SMTP(host, porta, timeout=60)
        smtp.starttls(context=contexto)
    smtp.login(usuario, senha)
    return smtp


def faltando(*nomes: str) -> list[str]:
    return [n for n in nomes if not env(n)]


def enviar_kindle(epubs: list[Path]) -> None:
    falta = faltando("GMAIL_USUARIO", "GMAIL_SENHA_APP", "KINDLE_EMAIL")
    falta = [SINONIMOS.get(f, f) for f in falta] if EN else falta
    if falta:
        print(f"::warning::Kindle: missing secret {', '.join(falta)}. Nothing was sent." if EN else
              f"::warning::Kindle: falta o segredo {', '.join(falta)}. Nada foi enviado.")
        return
    with conectar() as smtp:
        for arq in epubs:
            msg = EmailMessage()
            msg["From"] = env("GMAIL_USUARIO")
            msg["To"] = env("KINDLE_EMAIL")
            msg["Subject"] = arq.stem
            msg.set_content("Today's edition is attached." if EN else "A edição de hoje segue em anexo.")
            msg.add_attachment(arq.read_bytes(), maintype="application",
                               subtype="epub+zip", filename=arq.name)
            smtp.send_message(msg)
            print(f"Enviado ao Kindle: {arq.name}")


def enviar_email(pagina: Path, anexo: Path | None) -> None:
    falta = faltando("GMAIL_USUARIO", "GMAIL_SENHA_APP", "EMAIL_DESTINO")
    falta = [SINONIMOS.get(f, f) for f in falta] if EN else falta
    if falta:
        print(f"::warning::Email: missing secret {', '.join(falta)}. Nothing was sent." if EN else
              f"::warning::E-mail: falta o segredo {', '.join(falta)}. Nada foi enviado.")
        return
    texto = pagina.read_text(encoding="utf-8")
    titulo = re.search(r"<title>(.*?)</title>", texto, re.S)
    manchete = re.search(r'<div class="manchete">(.*?)</div>', texto, re.S)
    assunto = titulo.group(1) if titulo else pagina.stem
    if manchete:
        assunto += f": {manchete.group(1)}"
    import html as _html
    assunto = _html.unescape(assunto)

    cid = make_msgid(domain="jornal.local")
    texto = texto.replace('src="cid:cabecalho"', f'src="cid:{cid[1:-1]}"')
    msg = EmailMessage()
    msg["From"] = env("GMAIL_USUARIO")
    msg["To"] = ", ".join(d.strip() for d in env("EMAIL_DESTINO").split(",") if d.strip())
    msg["Subject"] = assunto
    msg.set_content("Today's newspaper is in the body of this email (open it in an app that shows HTML)."
                    if EN else
                    "Seu jornal de hoje está no corpo deste e-mail (abra num leitor que mostre HTML).")
    msg.add_alternative(texto, subtype="html")
    cabecalho = pagina.parent / "cabecalho.png"
    if cabecalho.exists():
        msg.get_payload()[1].add_related(cabecalho.read_bytes(), maintype="image",
                                         subtype="png", cid=cid)
    if anexo and anexo.exists():
        msg.add_attachment(anexo.read_bytes(), maintype="application",
                           subtype="epub+zip", filename=anexo.name)
    with conectar() as smtp:
        smtp.send_message(msg)
    print(f"Enviado por e-mail: {assunto}")


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("modo", choices=["kindle", "email"])
    p.add_argument("arquivos", nargs="+", type=Path)
    p.add_argument("--anexo", type=Path)
    a = p.parse_args()
    if a.modo == "kindle":
        enviar_kindle(a.arquivos)
    else:
        for f in a.arquivos:
            enviar_email(f, a.anexo)


if __name__ == "__main__":
    try:
        main()
    except smtplib.SMTPAuthenticationError:
        sys.exit("The email server refused the login. Check GMAIL_USER and GMAIL_APP_PASSWORD "
                 "(it must be the 16-letter app password, not your normal password)." if EN else
                 "O e-mail recusou o login. Confira GMAIL_USUARIO e GMAIL_SENHA_APP "
                 "(precisa ser a senha de app de 16 letras, não a senha normal).")
