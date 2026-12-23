"# README" 
# Organizador de e-mails

Exercício 1 do curso da Danki Lab: automatizar uma tarefa repetitiva (limpar e organizar a caixa de entrada).

**Autor:** Eduardo Raymond Beniste
**E-mail:** eduardoraymondbeniste999@gmail.com
**WhatsApp:** (21) 99733-2750

## O que faz

O `organizar_emails.py` lê um CSV com as colunas `remetente` e `assunto` e sugere uma categoria para cada e-mail:

- Contas e segurança
- Vagas
- Cursos
- Lixeira (sugestão)
- Revisar à mão (quando não há regra)

O script **não acessa o Gmail e não apaga nada**. O `cronometro.py` compara o tempo de classificar na mão com o do script.

## Como rodar

É preciso ter o Python 3 instalado. Não há bibliotecas extras.

```bash
python organizar_emails.py lote1.csv
python cronometro.py lote1.csv
```

Há três arquivos de teste: `lote1.csv`, `lote2.csv` e `lote3.csv`.

## Antes e depois

| | Antes (na mão) | Depois (com o script) |
|---|---|---|
| Como era | Abrir e decidir e-mail por e-mail | Rodar um comando e revisar as sugestões |
| Lote 1 (5 e-mails) | a medir | 0,22 s de execução |
| Lote 2 (5 e-mails) | a medir | 0,12 s de execução |
| Lote 3 (5 e-mails) | a medir | 0,11 s de execução |

Os tempos do script são só da execução, no ambiente de teste. Não incluem preparar o CSV nem revisar o resultado.

### Resultado dos três testes

| Lote | Lixeira | Contas e segurança | Vagas | Cursos | Revisar |
|---|---|---|---|---|---|
| 1 | 2 | 2 | 1 | 0 | 0 |
| 2 | 2 | 1 | 1 | 1 | 0 |
| 3 | 1 | 1 | 0 | 0 | 3 |

Os dados de teste são parecidos com e-mails reais, com assuntos encurtados ou adaptados.

## Segurança

Este repositório não deve conter senhas, chaves de acesso nem dados de clientes.

# Organizador de e-mails

Exercício 1 do curso da Danki Lab.

## A tarefa

Escolher uma tarefa repetitiva e automatizar. A escolhida foi **limpar e organizar a caixa de entrada**: separar propagandas e newsletters do que precisa ser guardado, como vagas, cursos, contas e avisos de segurança.

**Autor:** Eduardo Raymond Beniste
**E-mail:** eduardoraymondbeniste999@gmail.com
**WhatsApp:** (21) 99733-2750

## O que faz

O `organizar_emails.py` lê um CSV com as colunas `remetente` e `assunto` e sugere uma categoria para cada e-mail:

- Contas e segurança
- Vagas
- Cursos
- Lixeira (sugestão)
- Revisar à mão (quando não há regra)

O script **não acessa o Gmail e não apaga nada**. O `cronometro.py` compara o tempo de classificar na mão com o do script.

## Como rodar

É preciso ter o Python 3 instalado. Não há bibliotecas extras.

```bash
python organizar_emails.py lote1.csv
python cronometro.py lote1.csv
```

Há três arquivos de teste: `lote1.csv`, `lote2.csv` e `lote3.csv`.

## Antes e depois

| | Antes (na mão) | Depois (com o script) |
|---|---|---|
| Como era | Abrir e decidir e-mail por e-mail | Rodar um comando e revisar as sugestões |
| Lote 1 (5 e-mails) | a medir | 0,22 s de execução |
| Lote 2 (5 e-mails) | a medir | 0,12 s de execução |
| Lote 3 (5 e-mails) | a medir | 0,11 s de execução |
| **Total (15 e-mails)** | **a medir** | **cerca de 0,44 s** |

Para preencher o tempo "antes", rode o `cronometro.py` nos três lotes.

Os tempos do script são só da execução, no ambiente de teste. Não incluem preparar o CSV nem revisar o resultado.

### Resultado dos três testes

| Lote | Lixeira | Contas e segurança | Vagas | Cursos | Revisar |
|---|---|---|---|---|---|
| 1 | 2 | 2 | 1 | 0 | 0 |
| 2 | 2 | 1 | 1 | 1 | 0 |
| 3 | 1 | 1 | 0 | 0 | 3 |

Os dados de teste são parecidos com e-mails reais, com assuntos encurtados ou adaptados.

## Segurança

Este repositório não deve conter senhas, chaves de acesso nem dados de clientes.
