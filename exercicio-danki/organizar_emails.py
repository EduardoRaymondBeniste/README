"""Classifica e-mails de um CSV (colunas: remetente,assunto). Só sugere: não apaga nada.
Uso: python organizar_emails.py lote1.csv"""
import csv
import sys
from collections import Counter

# A ordem importa: segurança e contas vêm antes das propagandas.
REGRAS = [
    ("Contas e segurança", "assunto", ["alerta de segurança", "seu acesso", "nfs-e", "nota fiscal", "unidade "]),
    ("Contas e segurança", "remetente", ["accounts.google.com", "nubank.com.br", "smartfit.com"]),
    ("Vagas", "remetente", ["jobs-noreply@linkedin.com", "jobalerts-noreply@linkedin.com"]),
    ("Cursos", "remetente", ["app.disco.co", "brasilgeo.ai"]),
    ("Lixeira (sugestão)", "remetente", [
        "nytimes.com", "infomoney.com.br", "canalenergia.com.br", "medium.com", "empiricus.com.br",
        "udemymail.com", "fiaonline.com.br", "contato@dankicode.com", "rocketseat.com.br",
        "dribbble.com", "hackernoon.com", "dev.to", "jotform.com", "fly.io", "dio.me",
        "universidadedointercambio.com"]),
]

def classificar(remetente, assunto):
    campos = {"remetente": remetente.lower(), "assunto": assunto.lower()}
    for categoria, campo, termos in REGRAS:
        if any(t in campos[campo] for t in termos):
            return categoria
    return "Revisar à mão"

def main(caminho):
    with open(caminho, encoding="utf-8") as f:
        linhas = list(csv.DictReader(f))
    total = Counter()
    for e in linhas:
        cat = classificar(e["remetente"], e["assunto"])
        total[cat] += 1
        print(f"{cat:20} | {e['remetente']:34} | {e['assunto'][:45]}")
    print("\nResumo:", dict(total), f"| total: {len(linhas)}")

if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Uso: python organizar_emails.py arquivo.csv")
    main(sys.argv[1])
