"""Exercício 1 Danki Lab: organizar e-mails e cronometrar (na mão x script).
Autor: Eduardo Raymond Beniste
Como rodar: python exercicio_danki.py
Só sugere categorias: não acessa o Gmail e não apaga nada."""
import time

OPCOES = ["Contas e segurança", "Vagas", "Cursos", "Lixeira (sugestão)", "Revisar à mão"]

# (remetente, assunto)
LOTES = [
    [("no-reply@accounts.google.com", "Alerta de segurança"),
     ("atendimento@dankicode.com", "Seu acesso ao Danki Lab"),
     ("oi@rocketseat.com.br", "Já tem assunto pra puxar na ceia?"),
     ("jobs-noreply@linkedin.com", "CAST está contratando para um cargo de API"),
     ("editorpicks@nytimes.com", "U.S. ramps up planning")],
    [("contato@dankicode.com", "11 aulas novas em dezembro"),
     ("jobalerts-noreply@linkedin.com", "Analista de Sistemas Sênior"),
     ("codingtemple@app.disco.co", "Happy Holidays! Here's Your Schedule"),
     ("todomundo@nubank.com.br", "Saiba como se proteger de golpes"),
     ("ead@dio.me", "Sua bolsa de estudo")],
    [("unidade@smartfit.com", "Unidade fechada falta de Luz"),
     ("info@realpython.com", "AI Agent Memory in Python"),
     ("notification@a.santanderopenacademy.com", "Temos novidades sobre sua inscrição"),
     ("googlecloud@google.com", "Como executivos recebem o ROI com a IA"),
     ("atendimento@mail1.empiricus.com.br", "Ganhe em dólar")],
]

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

def main():
    total_manual = total_script = acertos = 0
    for n, lote in enumerate(LOTES, 1):
        print(f"\n=== Lote {n} ===")
        print("  ".join(f"{i}={nome}" for i, nome in enumerate(OPCOES, 1)))
        input("Aperte Enter para começar a cronometrar...")

        inicio = time.perf_counter()
        respostas = []
        for remetente, assunto in lote:
            print(f"\n{remetente}\n{assunto}")
            respostas.append(perguntar())
        manual = time.perf_counter() - inicio

        inicio = time.perf_counter()
        automatico = [classificar(e) for e in lote]
        script = time.perf_counter() - inicio

        print()
        for (remetente, _), cat in zip(lote, automatico):
            print(f"{cat:20} | {remetente}")
        iguais = sum(a == b for a, b in zip(respostas, automatico))
        print(f"\nLote {n}: na mão {manual:.1f} s | script {script * 1000:.2f} ms | iguais {iguais}/5")
        total_manual += manual
        total_script += script
        acertos += iguais

    print("\n=== RESULTADO FINAL (copie para o README) ===")
    print(f"Antes (na mão): {total_manual:.1f} s")
    print(f"Depois (classificação pelo script): {total_script * 1000:.2f} ms")
    print(f"Concordância: {acertos} de 15 e-mails")

if __name__ == "__main__":
    try:
        main()
        input("\nAperte Enter para fechar.")
    except (KeyboardInterrupt, EOFError):
        print("\nTeste interrompido.")
