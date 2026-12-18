# Controle de qualidade de amostras 🧪💻

Meu primeiro projeto de estudo em Python, criado a partir da minha experiência com laboratório e controle de qualidade.

O programa cadastra amostras, confere se o pH está dentro da faixa aceitável (6,5 a 7,5) e mostra um resumo no final.

## Como executar

Com o Python instalado, rode no terminal:

```bash
python controle_qualidade.py
```

Digite o nome e o pH de cada amostra. Para encerrar, digite `fim` no nome da amostra.

## Exemplo

```text
=== Controle de qualidade de amostras ===
Nome da amostra: Amostra A
pH da amostra (ex.: 7.0): 7,0
-> Amostra A: pH 7.0 — aprovada

Nome da amostra: Amostra B
pH da amostra (ex.: 7.0): 5,8
-> Amostra B: pH 5.8 — reprovada

Nome da amostra: fim

=== Resumo ===
Total de amostras: 2
Aprovadas: 1
Reprovadas: 1
pH médio: 6.40
```

## O que pratiquei neste projeto

- Entrada de dados com `input()` e conversão com `float()`
- Tratamento de entrada inválida com `try` / `except`
- Decisões com `if`
- Funções
- Listas e laços de repetição
- Cálculo de média e resumo dos resultados

## Sobre mim

Sou estudante de Análise e Desenvolvimento de Sistemas (ADS) e estou construindo minha base em Python, dados e inteligência artificial. Minha trajetória anterior inclui laboratório, controle de qualidade e documentação técnica — e este projeto junta esse conhecimento com o que estou aprendendo em programação.

> Projeto de estudo, feito para praticar os fundamentos de Python.
