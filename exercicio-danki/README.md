# Organizador de e-mails

Exercício 1 do curso da Danki Lab: automatizar uma tarefa repetitiva.
**Autor:** Eduardo Raymond Beniste ([GitHub](https://github.com/EduardoRaymondBeniste))

## A tarefa

Classificar os e-mails da caixa de entrada, separando propagandas do que precisa ser guardado (vagas, cursos, contas e segurança).

## Antes x Depois (15 e-mails, 3 lotes de 5)

| | Antes (na mão) | Depois (com o script) |
|---|---|---|
| Como era | Ler e decidir um por um | Rodar um comando e revisar as sugestões |
| Tempo total | **1 min 41,85 s** (101,85 s) | **cerca de 0,44 s** |
| Média por e-mail | cerca de 6,8 s | cerca de 0,03 s |

**Economia na classificação:** cerca de 101 s (1 min 41 s) a cada 15 e-mails.

O tempo manual foi cronometrado por mim. O tempo do script é a soma de três execuções (0,22 s, 0,12 s e 0,11 s) no ambiente de teste. Não inclui preparar o CSV nem revisar o resultado.

## Resultado

| Lote | Lixeira | Contas e segurança | Vagas | Cursos | Revisar à mão |
|---|---|---|---|---|---|
| 1 | 2 | 2 | 1 | 0 | 0 |
| 2 | 2 | 1 | 1 | 1 | 0 |
| 3 | 1 | 1 | 0 | 0 | 3 |

12 dos 15 e-mails receberam categoria automática; 3 ficaram para revisão manual por não haver regra.

## Como rodar

Requer Python 3, sem bibliotecas extras.

```bash
python organizar_emails.py lote1.csv   # classifica um lote
python cronometro.py lote1.csv         # você classifica e compara o tempo
python exercicio_danki.py              # os três lotes, com cronômetro
```

Opcional: `python exercicio_danki_gmail.py` lê os 10 e-mails mais recentes do Gmail em modo somente leitura. Exige senha de app, que não é salva.

## Arquivos

- `organizar_emails.py`: regras de classificação
- `cronometro.py`: comparação de tempo
- `exercicio_danki.py`: versão completa em um arquivo
- `exercicio_danki_gmail.py`: versão opcional com Gmail
- `lote1.csv`, `lote2.csv`, `lote3.csv`: dados de teste
- `resultados.txt`: saída das três execuções

## Dados e segurança

Os remetentes dos CSVs são endereços de empresas e serviços tirados da minha caixa de entrada, com assuntos encurtados ou adaptados e um endereço generalizado. Não há e-mails de pessoas nem dados de clientes. Os scripts não apagam nada e não há senhas no repositório.

Desenvolvido com ajuda de IA (Claude).
