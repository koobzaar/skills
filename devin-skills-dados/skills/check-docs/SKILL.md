---
name: check-docs
description: Confere a documentação da versão instalada antes de usar uma biblioteca ou API. Use ao escrever código com função pouco comum, biblioteca nova, API externa ou mudança de versão.
triggers:
  - model
---

# Conferir a documentação

1. Veja a versão em uso: arquivo de dependências ou `python -m pip show PACOTE`.
2. Confira a assinatura no que está instalado: `python -c "import pandas as pd; help(pd.merge)"`. Se não bastar, leia a documentação oficial daquela versão, só a página necessária.
3. Siga o que está documentado. Se o código do projeto faz diferente, mostre a diferença e pergunte.
4. Não achou: diga "não confirmei" e teste em um exemplo mínimo.

Dispense para Python básico e para funções que o projeto já usa do mesmo jeito. Não envie código nem dado da empresa em busca na internet.
