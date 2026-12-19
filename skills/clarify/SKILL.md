---
name: clarify
description: Descobre o que o usuário quer de verdade, com uma pergunta por vez, até ter cerca de 95% de confiança. Use quando o pedido não diz para quem, por quê, como é o sucesso ou qual é o limite, em projeto novo, ou quando você perceber que está preenchendo lacunas sozinho.
argument-hint: "[pedido e, se houver, caminho dos dados]"
---

# Entender o pedido

O que a pessoa pede e o que ela quer costumam ser coisas diferentes. O momento mais barato de descobrir é antes de existir spec ou código.

**Não use** em pedido claro e fechado, dúvida simples, operação mecânica ou quando o usuário pediu velocidade. Precisa do usuário respondendo: em execução automática, registre o bloqueio em vez de adivinhar.

## 1. Escreva sua hipótese, com um número

Antes, leia o que já responde sozinho: o código citado, o README e, se houver arquivo, o perfil dos dados, que não mostra valores:

```bash
python "$APPDATA/devin/scripts-dados/perfil_dados.py" ARQUIVO --chave COLUNAS_DA_CHAVE
```

```text
HIPÓTESE: você quer saber quais clientes pararam de comprar, e "relatório" foi a palavra que veio.
CONFIANÇA: 30%. Falta saber quem usa e o que conta como "parou".
```

Abaixo de 70%, diga o que falta. Se você não consegue prever a reação do usuário, o número está alto demais.

## 2. Uma pergunta por vez, com seu palpite

```text
P: <uma pergunta>
PALPITE: <resposta e o motivo>
```

Espere a resposta. A terceira pergunta costuma depender da primeira, e uma lista recebe respostas rasas. O palpite ajuda porque reagir é mais rápido do que criar uma resposta do zero. Mostre que aceita estar errado.

Pergunte primeiro o que mais muda a solução: quem usa, por que agora, como se sabe que deu certo, qual é o limite. Em dados, também o que cada linha da saída representa, a chave e os casos de borda que o perfil mostrou: repetição, nulo, data, unidade, registro sem par.

## 3. Separe o que ele quer do que acha que deveria querer

Desconfie de "escalável", "robusto", "moderno" ou "do jeito que todo mundo faz" sem nada concreto. Pergunte:

> Se você não tivesse que justificar isso para ninguém, o que você queria de verdade?

## 4. Devolva com as palavras dele

```text
É isto que eu entendi:

- Resultado:
- Quem usa:
- Por que agora:
- Sucesso: <como se confere>
- Limite:
- Casos de borda: <caso → decisão>
- Fora do escopo:

Sim, não ou ajusta?
```

"Fora do escopo" é obrigatório. Metade do desalinhamento é desacordo silencioso sobre o que não será feito.

## 5. Espere um sim de verdade

"O que você achar melhor" é delegação: ofereça duas opções concretas. "Parece bom" é ambíguo: pergunte se ele mudaria algo. Se corrigir, ajuste e devolva de novo.

## 6. Pare

Com o sim, entregue o resumo, ofereça o próximo passo (`spec` ou `chase-goal`) e **encerre o turno**. Não comece o trabalho seguinte.

## Quando parar de perguntar

Quando você consegue prever a reação do usuário às próximas três perguntas. Se várias rodadas passarem sem a confiança subir, diga: "Fiz X perguntas e ainda não consigo prever suas respostas. Falta algo mais básico. Quer dar um passo atrás?"

## Desculpas comuns

| Desculpa | Realidade |
| --- | --- |
| "O pedido está claro" | Se você não escreve o resultado em uma frase, não está. |
| "Perguntar demais faz perder tempo" | Construir a coisa errada faz perder muito mais. |
| "Descubro enquanto faço" | Depois que existe código, mudar custa muito mais. |
| "Ele disse que eu decido" | Isso é delegação, não decisão. Dê duas opções. |

## Sinais de alerta

- Três ou mais perguntas na mesma mensagem, ou pergunta sem palpite.
- Perguntar o que está no código ou no perfil.
- Escrever spec ou plano antes do sim.
- Resumo sem "Fora do escopo".
