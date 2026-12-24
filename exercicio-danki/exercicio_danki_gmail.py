"""Exercício 1 Danki Lab: ler o Gmail, classificar e cronometrar.
Autor: Eduardo Raymond Beniste
Como rodar: python exercicio_danki_gmail.py
Somente leitura: não apaga, não move e não marca como lido.
A senha de app é digitada na hora e nunca é salva."""
import email
import imaplib
import time
from email.header import decode_header, make_header
from email.utils import parseaddr


USUARIO = ""  # preenchido na hora de rodar
QUANTOS = 10

OPCOES = ["Contas e segurança", "Vagas", "Cursos", "Lixeira (sugestão)", "Revisar à mão"]

# A ordem importa: segurança e contas vêm antes das propagandas.
REGRAS = [
    (0, 1, ["alerta de segurança", "seu acesso", "nfs-e", "nota fiscal", "unidade "]),
    (0, 0, ["accounts.google.com", "nubank.com.br", "smartfit.com"]),
    (1, 0, ["jobs-noreply@linkedin.com", "jobalerts-noreply@linkedin.com"]),
    (2, 0, ["app.disco.co", "brasilgeo.ai"]),
    (3, 0, ["nytimes.com", "infomoney.com.br", "canalenergia.com.br", "medium.com",
            "empiricus.com.br", "udemymail.com", "fiaonline.com.br", "contato@dankicode.com",
            "rocketseat.com.br", "dribbble.com", "hackernoon.com", "dev.to", "jotform.com",
            "fly.io", "dio.me", "universidadedointercambio.com"]),
]

def classificar(email):
    for categoria, campo, termos in REGRAS:  # campo: 0 = remetente, 1 = assunto
        if any(t in email[campo].lower() for t in termos):
            return OPCOES[categoria]
    return "Revisar à mão"

def perguntar():
    while True:
        r = input("Categoria (1-5): ").strip()
        if r in ("1", "2", "3", "4", "5"):
            return OPCOES[int(r) - 1]
        print("Digite um número de 1 a 5.")

def texto(valor):
    try:
        return " ".join(str(make_header(decode_header(valor or ""))).split())
    except (LookupError, UnicodeError, ValueError):
        return valor or ""

def buscar_emails(senha):
    with imaplib.IMAP4_SSL("imap.gmail.com", timeout=30) as caixa:
        caixa.login(USUARIO, senha)
        caixa.select("INBOX", readonly=True)
        _, dados = caixa.search(None, "ALL")
        emails = []
        for numero in reversed(dados[0].split()[-QUANTOS:]):
            _, partes = caixa.fetch(numero, "(BODY.PEEK[HEADER.FIELDS (FROM SUBJECT)])")
            msg = email.message_from_bytes(partes[0][1])
            remetente = parseaddr(str(msg.get("From", "")))[1] or texto(msg.get("From"))
            emails.append((remetente, texto(msg.get("Subject")) or "(sem assunto)"))
        return emails

def main():
    global USUARIO
    USUARIO = input("Seu e-mail do Gmail: ").strip()
    senha = input("Senha de app (vai aparecer na tela): ").replace(" ", "")
    try:
        emails = buscar_emails(senha)
    except imaplib.IMAP4.error as erro:
        print(f"\nO Gmail recusou o acesso: {erro}\nUse uma SENHA DE APP, não a senha normal.")
        return
    except (OSError, UnicodeError) as erro:
        print(f"\nNão consegui conectar: {erro}")
        return
    if not emails:
        print("A caixa de entrada está vazia.")
        return

    print(f"\n{len(emails)} e-mails carregados.")
    print("  ".join(f"{i}={nome}" for i, nome in enumerate(OPCOES, 1)))
    input("Aperte Enter para começar a cronometrar...")

    inicio = time.perf_counter()
    respostas = []
    for remetente, assunto in emails:
        print(f"\n{remetente}\n{assunto}")
        respostas.append(perguntar())
    manual = time.perf_counter() - inicio

    inicio = time.perf_counter()
    automatico = [classificar(e) for e in emails]
    script = time.perf_counter() - inicio

    print()
    for (remetente, _), categoria in zip(emails, automatico):
        print(f"{categoria:20} | {remetente}")
    iguais = sum(a == b for a, b in zip(respostas, automatico))
    print("\n=== RESULTADO (copie para o README) ===")
    print(f"Antes (na mão): {manual:.1f} s")
    print(f"Depois (classificação pelo script): {script * 1000:.2f} ms")
    print(f"Concordância: {iguais} de {len(emails)} e-mails")

if __name__ == "__main__":
    try:
        main()
        input("\nAperte Enter para fechar.")
    except (KeyboardInterrupt, EOFError):
        print("\nTeste interrompido.")
