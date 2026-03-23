# Semana 07 - Turma 1 (Sem-07-T1)

Exercícios de **estruturas condicionais** em Python, utilizando funções para organizar o código em três etapas: entrada de dados, processamento e saída de dados.

---

## Questão 1 — Tratamento por sexo (`Sem-07-T1-Q1.py`)

**Enunciado:** Leia o nome e o sexo de uma pessoa (1 = masculino, 2 = feminino) e mostre o nome precedido de "Ilmo Sr." ou "Ilma Sra." conforme o sexo informado.

**Como funciona:**

1. `entrada_dados()` — solicita ao usuário o nome (string) e o sexo (inteiro: 1 ou 2).
2. `processar_dados(nome, sexo)` — usa `if/elif` para verificar o sexo e montar a string com o tratamento correto ("Ilmo Sr." ou "Ilma Sra.").
3. `saida_dados(mensagem)` — imprime a mensagem final na tela.

**Conceitos utilizados:** `input()`, `int()`, `if/elif`, f-strings.

---

## Questão 2 — Número ímpar? (`Sem-07-T1-Q2.PY`)

**Enunciado:** Leia um número inteiro e mostre `True` se for ímpar ou `False` caso contrário. Caso a entrada não seja um número, exiba uma mensagem de erro.

**Como funciona:**

1. `entrada_dados()` — lê um número inteiro com tratamento de exceção (`try/except ValueError`). Se o usuário digitar algo inválido, o programa exibe "Entrada inválida..." e encerra com `exit()`.
2. `processar_dados(numero)` — verifica se o número é ímpar usando o operador módulo (`%`). Retorna `True` ou `False`.
3. `saida_dados(resultado)` — imprime o resultado booleano.

**Conceitos utilizados:** `try/except`, `exit()`, operador `%`, valores booleanos.

---

## Questão 3 — Sinal de trânsito (`Sem-07-T1-Q3.py`)

**Enunciado:** Leia a cor de um sinal de trânsito ("V" = verde, "A" = amarelo, "E" = vermelho) e retorne "Siga", "Atenção" ou "Pare".

**Como funciona:**

1. `entrada_dados()` — lê um caractere e converte para maiúsculo com `.upper()`.
2. `processar_dados(cor)` — usa `if/elif` para mapear a letra à mensagem correspondente:
   - `"V"` → `"Siga"`
   - `"A"` → `"Atenção"`
   - `"E"` → `"Pare"`
3. `saida_dados(mensagem)` — imprime a mensagem.

**Conceitos utilizados:** `.upper()`, `if/elif`.

---

## Questão 4 — Classificação de caractere (`Sem-07-T1-q4.py`)

**Enunciado:** Leia um caractere e mostre se é "vogal", "consoante", "número" ou "símbolo". Cedilha, acentuados, espaço e outros são tratados como "símbolo".

**Como funciona:**

1. `entrada_dados()` — lê um caractere digitado pelo usuário.
2. `processar_dados(caractere)` — verifica em cadeia:
   - Se o caractere está no alfabeto (a-z, A-Z), verifica se é vogal ou consoante usando `.lower()`.
   - Se é um dígito (`.isdigit()`), classifica como "número".
   - Caso contrário, classifica como "símbolo".
3. `saida_dados(mensagem)` — imprime a classificação.

**Conceitos utilizados:** operador `in` com string de letras, `.lower()`, `.isdigit()`, `if/elif/else`.

---

## Questão 5 — Média com bônus (`Sem-07-T1-q5.py`)

**Enunciado:** Leia três notas de um aluno. Calcule a média. Se a terceira nota for superior a 8, o aluno ganha +1 ponto na média. Se a média ultrapassar 10, deve ser ajustada para 10.

**Como funciona:**

1. `entrada_dados()` — lê três notas como `float`.
2. `processar_dados(nota1, nota2, nota3)` — calcula a média aritmética `(n1 + n2 + n3) / 3`. Se `nota3 > 8`, soma 1 à média. Se a média resultante for maior que 10, limita em 10.
3. `saida_dados(media)` — imprime a média formatada com 2 casas decimais se for decimal, ou como inteiro se for exata.

**Conceitos utilizados:** `float()`, operadores aritméticos, `if` encadeado, formatação condicional com f-string e `:.2f`.
