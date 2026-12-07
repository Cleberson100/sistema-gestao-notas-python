# Sistema de Gestão de Notas

Aplicação de terminal desenvolvida em Python para receber notas, validar entradas, calcular a média e apresentar a situação do aluno.

## Funcionalidades

- Receber notas até que o usuário informe `-1`.
- Aceitar somente notas entre `0` e `10`.
- Rejeitar valores fora do intervalo permitido.
- Tratar entradas que não sejam numéricas.
- Armazenar as notas válidas em uma lista.
- Calcular a média por meio de uma função reutilizável.
- Classificar o aluno como **Aprovado** ou **Reprovado**.
- Exibir um relatório final com as notas, média e situação.
- Informar quando nenhuma nota tiver sido cadastrada, evitando divisão por zero.

## Regra de aprovação

- Média maior ou igual a 7: **Aprovado**.
- Média inferior a 7: **Reprovado**.

## Conceitos de Python praticados

- Funções e retorno de valores
- Listas e método `append()`
- Estrutura de repetição `while`
- Estruturas condicionais `if / elif / else`
- Tratamento de exceções com `try / except`
- Conversão de dados com `float()`
- Funções nativas `sum()` e `len()`
- Interpolação de strings com f-strings

## Como executar

É necessário ter o Python 3 instalado.

No terminal, entre na pasta do projeto e execute:

```bash
python main.py
```

Em alguns sistemas, pode ser necessário utilizar:

```bash
python3 main.py
```

## Exemplo de execução

```text
Digite uma nota de 0 a 10 (ou -1 para encerrar): 9
Digite uma nota de 0 a 10 (ou -1 para encerrar): 8
Digite uma nota de 0 a 10 (ou -1 para encerrar): 9
Digite uma nota de 0 a 10 (ou -1 para encerrar): -1

--- RELATORIO FINAL ---
Notas inseridas: [9.0, 8.0, 9.0]
Media final: 8.7
Situacao: Aprovado
```

## Autor

Cleberson Andrade Alves Santos

Projeto acadêmico de Análise e Desenvolvimento de Sistemas, desenvolvido para praticar lógica de programação com Python.
