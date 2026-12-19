---
name: implement
description: Implementa as tarefas de um spec aprovado, com teste, conferência e commit em cada uma. Use quando pedirem para implementar um spec ou continuar um que ficou pela metade. Com auto, faz o plano inteiro.
argument-hint: "[specs/arquivo.md] [auto]"
---

# Implementar

Siga também `small-steps` e `data-tests`.

- **`/implement`**: faz a próxima tarefa aberta e para.
- **`/implement auto`**: faz todas as tarefas em sequência. Tira a espera entre elas, não a verificação.

## Antes

1. Exija um spec com plano `aprovado` em `specs/`. Se não houver, pare e indique `/spec`. Não invente requisito. Mudança pequena e clara pode seguir só com o pedido.
2. Rode `git status --porcelain`. Havendo mudança que não é deste trabalho, pare e pergunte.
3. Se estiver na branch principal, crie uma branch.
4. No modo `auto`, mostre o plano e espere um "sim" claro. "Parece bom" não vale.

## Cada tarefa

1. Leia o aceite e só o contexto necessário.
2. Escreva um teste que falha para o comportamento esperado.
3. Escreva o mínimo de código para ele passar.
4. Rode a suíte para ver se algo quebrou.
5. Rode a conferência da tarefa. Saída longa vai para arquivo.
6. Faça o commit só do que a tarefa tocou, nunca `git add -A` às cegas, e marque `[x]` no plano.

Aprovar o plano autoriza esses commits. Push e merge, não.

## Pare e pergunte

- O teste não passa e a correção não é óbvia: siga `debug-case`.
- O spec é ambíguo ou falta uma decisão.
- A tarefa é arriscada ou não se desfaz com `git revert`: apagar dado, sobrescrever fonte, mexer em credencial.

Resolvido o bloqueio, `/implement auto` continua da próxima tarefa aberta.

## No fim

Com todas as tarefas feitas, rode a suíte completa e cada item de "Pronto quando". Se tudo passou, mude a situação do spec para `implementado`. Responda com um relatório conciso, sem narrar os passos:

- o que foi implementado e o que resolve, em palavras simples;
- como funciona agora, só com os detalhes que o usuário precisa saber;
- métrica, só se importar para o resultado;
- o que ficou diferente do spec, falta ou não foi testado, se houver;
- o que você notou e não mexeu, se houver.

Depois da última tarefa, indique `/review` em sessão nova e `/check-numbers` se houver arquivo ou número para entregar.
