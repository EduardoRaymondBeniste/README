"""Compara o tempo de classificar na mão com o do script.
Uso: python cronometro.py lote1.csv  (com organizar_emails.py na mesma pasta)"""
import csv
import sys
import time

from organizar_emails import classificar

OPCOES = ["Contas e segurança", "Vagas", "Cursos", "Lixeira (sugestão)", "Revisar à mão"]

def main(caminho):
    with open(caminho, encoding="utf-8") as f:
        emails = list(csv.DictReader(f))
    print("  ".join(f"{n}={nome}" for n, nome in enumerate(OPCOES, 1)))
    input("Aperte Enter para começar...")

    inicio = time.perf_counter()
    respostas = []
    for e in emails:
        print(f"\n{e['remetente']}\n{e['assunto']}")
        r = ""
        while r not in ("1", "2", "3", "4", "5"):
            r = input("Categoria (1-5): ").strip()
        respostas.append(OPCOES[int(r) - 1])
    manual = time.perf_counter() - inicio

    inicio = time.perf_counter()
    automatico = [classificar(e["remetente"], e["assunto"]) for e in emails]
    script = time.perf_counter() - inicio

    iguais = sum(a == b for a, b in zip(respostas, automatico))
    print(f"\nNa mão: {manual:.1f} s")
    print(f"Script (só a classificação): {script * 1000:.2f} ms")
    print(f"Diferença: {manual - script:.1f} s")
    print(f"Você e o script concordaram em {iguais} de {len(emails)}")

if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Uso: python cronometro.py arquivo.csv")
    main(sys.argv[1])
