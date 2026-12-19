---
name: chase-goal
description: Busca uma meta medida por comando, testando uma hipótese por vez, com registro e limite de gasto. Use quando o resultado desejado é claro mas o caminho não, como extração com IA, acerto de modelo ou lentidão, no lugar de um spec fechado.
argument-hint: "[META.md ou descrição da meta]"
---

# Perseguir a meta

Quando ninguém sabe qual solução funciona, um spec detalhado só registra palpites. Aqui se fixa **como medir** e se deixa **como fazer** em aberto.

| Fixo, só o usuário muda | Livre, muda a cada experimento |
| --- | --- |
| Meta, formato da saída, gabarito, comando de medida, limites | Arquitetura, modelo, prompt, biblioteca, ordem das etapas |

## 1. Antes de começar

Precisa existir um `META.md` aprovado pelo usuário. Se não existir, escreva um a partir de [META-modelo.md](META-modelo.md), usando `clarify` para o que faltar, e pare para a aprovação.

Não comece o ciclo sem estes quatro itens:

1. **Medida em um comando**, de preferência `bash medir.sh`, que devolva um número e termine com código 0 só quando a meta for atingida. Se a medida depende de opinião, ainda não há meta.
2. **Gabarito conferido por uma pessoa**, dividido em desenvolvimento e validação. Um gabarito gerado por modelo só mede se os modelos concordam entre si.
3. **Linha de base:** o número do que já existe hoje.
4. **Uma fatia de ponta a ponta vista pelo usuário.** Rode 2 ou 3 casos até a saída final e mostre. É aqui que se descobre que a meta estava errada, enquanto ainda é barato.

## 2. Ciclo

Conversa longa encarece cada turno e piora o modelo. Por isso você **coordena** e cada experimento roda em um subagente `experimentador` novo, com contexto próprio. Não leia saídas completas nem arquivos grandes na sessão principal.

1. **Escolha a causa** de erro que mais pesa, pelo resumo da medida e por `EXPERIMENTOS.md`. Não repita tentativa.
2. **Escreva a hipótese:** "mudar X deve corrigir Y casos".
3. **Chame um `experimentador` novo**, em primeiro plano. Passe a causa, a hipótese, o que já foi tentado e o limite de gasto. Um por vez, porque dois mudariam o mesmo código. Nunca use `subagent_general` no lugar dele: esse perfil herda o modelo da sessão principal, que costuma ser o mais caro.
4. **Meça você mesmo** com `bash medir.sh > saida/medida.txt 2>&1; echo $?; tail -n 25 saida/medida.txt`. Não aceite só o número do subagente.
5. **Decida pelo número.** Melhorou sem piorar outro campo: commit. Não melhorou: desfaça com `git restore` os arquivos que ele mudou e remova os que ele criou.
6. **Registre** uma linha em `EXPERIMENTOS.md`, inclusive do que falhou, e inclua no commit:

```text
| # | Hipótese | Mudança | Antes → depois | Custo e tempo | Decisão |
```

`META.md`, `EXPERIMENTOS.md` e os commits guardam todo o estado. Dá para continuar em outra sessão sem perder nada, e é o que você deve sugerir a cada 5 experimentos.

Se o `experimentador` não estiver disponível, pare e avise o usuário. Sem subagentes, o caminho é um experimento por sessão, e o modelo é escolha dele.

## 3. Gaste pouco

- Guarde em cache o resultado de toda chamada paga, com chave feita de entrada, modelo e prompt. Reavaliar não pode custar de novo.
- Tente a regra simples antes do modelo, e o modelo barato antes do caro.
- Estime o custo antes de rodar em lote. Se passar do limite do `META.md`, pergunte.

## 4. Pare e mostre ao usuário

Pare quando acontecer qualquer um destes:

- Meta atingida no desenvolvimento.
- Limite de gasto, tempo ou número de experimentos do `META.md`.
- Três experimentos seguidos sem melhora em `EXPERIMENTOS.md`. Resuma o que foi descartado e proponha mudar de abordagem, não de detalhe.
- Os erros mostram que o gabarito ou a própria meta está errada. Não ajuste por conta própria.

Em cada parada, entregue: número atual contra a base, três saídas reais para a pessoa olhar, maior causa de erro restante, gasto estimado e próximo passo.

## 5. Validação final

Rode o conjunto de validação **uma vez**, no fim. Durante o ciclo, não abra esses arquivos nem os erros deles. Se o resultado cair muito em relação ao desenvolvimento, a solução decorou os exemplos: relate isso, não ajuste até passar.

## Proibido

- Editar gabarito, comando de medida ou mínimo para alcançar a meta.
- Escrever regra para um documento específico.
- Esconder falha: caso sem resposta conta como erro, não sai da conta.
- Dizer que chegou lá sem colar a saída do comando de medida.

## Com o `/goal`

O `/goal` do Devin repete os turnos até concluir ou travar. Use só depois do item 1 completo:

```text
/goal Use a skill chase-goal com o META.md deste repositório, com um subagente experimentador novo por experimento. Conclua quando bash medir.sh terminar com código 0. Declare-se bloqueado após 5 experimentos ou em qualquer outra condição de parada da skill.
```
