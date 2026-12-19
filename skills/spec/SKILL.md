---
name: spec
description: Escreve um spec de uma página com o plano em passos, para aprovação antes do código. Use quando o caminho for conhecido e a mudança tocar vários arquivos, criar pipeline ou alterar regra de negócio.
argument-hint: "[pedido ou resumo da clarify]"
---

# Spec com plano

Não escreva código aqui. Mudança pequena e clara dispensa spec. Pedido vago começa por `clarify`. Se ninguém sabe qual solução funciona, use `chase-goal`.

## 1. Entenda antes de escrever

Leia só o código envolvido e o padrão que o projeto já segue. Confira colunas e tipos no dado ou no esquema, sem imprimir valores. Para leitura longa, dê ao subagente `explorer` uma pergunta fechada e confira os trechos que ele citar. Se uma dúvida muda o resultado, pergunte tudo em uma mensagem, com seu palpite.

## 2. Escreva `specs/<nome-curto>.md`

Uma página. Se já existir um spec desse trabalho, atualize em vez de criar outro.

```markdown
# <nome>

Situação: rascunho

## Objetivo
<o que muda e para quem, em até 3 linhas>

## Entrada e saída
<fonte, formato, colunas, o que é uma linha, chave>

## Regras e casos de borda
- <caso>: <decisão>

## Fora do escopo
- <item>

## Pronto quando
- <comando> → <resultado esperado>

## Passos
- [ ] 1. <o que passa a funcionar> | arquivos: <quais> | conferir: <comando e resultado>

## Em aberto
- <dúvida e palpite, ou "nada">
```

Para os passos:

- O primeiro vai da entrada à saída com uma amostra pequena. A parte mais incerta vem logo depois.
- Cada passo deixa o código rodando e tem a própria conferência.
- De 2 a 6 passos. Se precisar de mais, divida a entrega e escreva só a primeira parte.
- Diga o que fazer, não cole o código.

## 3. Releia como quem vai implementar

Todo caso de borda tem decisão? Todo "pronto quando" é um comando que pode falhar? Algum passo existe só por precaução? Corrija e corte.

## 4. Pare

Mostre o caminho do arquivo, as suposições e as dúvidas em até 8 linhas e peça aprovação. Com o ok, mude a situação para `aprovado`. Não comece a implementar na mesma resposta.
