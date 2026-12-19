---
name: implement
description: Implementa um spec aprovado passo a passo, conferindo e fazendo commit de cada um. Use quando pedirem para implementar um spec ou continuar um que ficou pela metade.
argument-hint: "[specs/arquivo.md] [número do passo, se quiser só um]"
---

# Implementar

## Antes

1. Leia o spec. Se não estiver `aprovado`, pare e peça a aprovação. Para mudança pequena sem spec, o pedido do usuário basta.
2. Rode `git status --short`. Se houver mudança que não é deste trabalho, pergunte antes de mexer.
3. Crie uma branch, se ainda estiver na principal. Trabalhe no primeiro passo sem marca.

## Para cada passo

1. Leia só os arquivos do passo.
2. Se ele cria ou muda uma regra, escreva antes um teste pequeno que falhe (veja `data-tests`).
3. Escreva o mínimo que atende ao passo, no padrão do projeto.
4. Rode a conferência do passo, com amostra quando o dado for grande. Saída longa vai para arquivo.
5. Passou: marque `[x]` no spec e faça um commit só desse passo. Aprovar o spec autoriza esses commits, mas não push nem merge.

Siga para o próximo sem pedir confirmação, a menos que o usuário tenha pedido um passo só.

## Pare e pergunte

- O spec está errado, ou surgiu um caso de borda sem decisão. Não invente a regra.
- O passo exige apagar dado, sobrescrever fonte, instalar dependência ou sair do escopo.
- A mesma conferência falhou depois de duas abordagens diferentes. Mostre o que tentou.

Nunca enfraqueça teste ou conferência para passar.

## No fim

Rode os testes e cada item de "Pronto quando". Se tudo passou, mude a situação do spec para `implementado`. Responda com um relatório conciso, sem narrar os passos:

- o que foi implementado e o que resolve, em palavras simples;
- como funciona agora, só com os detalhes que o usuário precisa saber;
- métrica, só se importar para o resultado;
- o que ficou diferente do spec, falta ou não foi testado, se houver.

Termine indicando `/review` em sessão nova, e `/check-numbers` se houver arquivo ou número para entregar.
