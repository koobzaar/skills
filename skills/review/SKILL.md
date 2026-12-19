---
name: review
description: Revisa o diff em uma passada e aponta só o que causa erro real. Use quando pedirem revisão de código ou antes de um merge.
argument-hint: "[branch, commit ou arquivo] [full]"
---

# Review

Só leitura: não corrija sem pedido. Funciona melhor em uma sessão que não escreveu o código. Chame o subagente `reviewer` só se o usuário pedir, com o diff a revisar e o spec, sem a sua opinião.

## Normal

1. Veja o tamanho com `git diff --stat BASE...HEAD`, em que BASE é a branch principal. Inclua o que ainda não teve commit. Se passar de umas 500 linhas, diga e comece pelos arquivos com regra de negócio.
2. Leia o spec, se houver, e depois o diff. Abra outro arquivo só para confirmar uma suspeita.
3. Procure, nesta ordem:
   - **Regra:** difere do spec ou do pedido?
   - **Linhas:** join que duplica ou perde, filtro no limite errado, nulo, tipo da chave, data e fuso.
   - **Falha escondida:** `except` que engole erro, saída pela metade, entrada vazia que passa.
   - **Risco:** fonte sobrescrita, credencial, dado real no Git ou no log, SQL montado com valor externo.
   - **Teste:** falharia se a regra nova estivesse errada?
4. Confirme cada achado: qual entrada causa qual resultado errado? Se não souber dizer, descarte. Na dúvida, reproduza com um exemplo mínimo.

Até 5 achados, do mais grave para o menos. Sem estilo, sem elogio. Nenhum achado é um resultado válido.

```text
Veredito: PODE SEGUIR | CORRIGIR ANTES
1. arquivo:linha: <problema> | entrada → resultado errado | correção sugerida
Já existia antes: <problema fora do diff, se for grave>
Não verifiquei: <o quê>
```

Depois da correção, confira só o que mudou. Não recomece a revisão.

## Com `full`

Use só se o usuário pedir, porque custa mais. Além do normal:

- sem limite de achados, separando o que bloqueia do que é melhoria;
- desempenho: leitura desnecessária, laço por linha, partição no Athena;
- simplicidade: repetição, camada sem uso, nome que engana;
- rode a suíte e, nas regras principais, quebre uma condição para ver se o teste acusa. Depois restaure o arquivo.
