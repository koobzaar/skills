---
name: check-numbers
description: Confere se a saída de um pipeline está certa, com contagens, conciliação e um segundo cálculo independente. Use antes de entregar um arquivo ou número. Complementa a review, que olha só o código.
argument-hint: "[saída] [entrada ou referência]"
---

# Conferir os números

Código limpo e teste verde não garantem número certo. Esta conferência olha o resultado. Ela não revisa estilo nem repete a `review`.

## Escolha o tamanho

| Situação | Faça |
| --- | --- |
| Exploração ou uso próprio | Passo 1 |
| Entrega para outra pessoa | Passos 1 e 2 |
| Número que decide algo, ou difícil de corrigir depois | Passos 1, 2 e 3 |

## 1. Formato e contagem

```bash
python "$APPDATA/devin/scripts-dados/perfil_dados.py" SAIDA --chave CHAVE
```

Confira: chave única, coluna toda nula, formato misto, linhas esperadas. Refaça a conta de linhas do início ao fim, e toda perda precisa de motivo:

```text
lidas 10.000 → filtro de status -1.200 → sem cadastro -35 → saída 8.765
```

## 2. Conciliação

- A soma da saída bate com a da entrada, descontado o que foi filtrado?
- Cada join manteve o número de linhas previsto? Quantas chaves ficaram sem par?
- Todos os períodos e categorias esperados aparecem? Algum está vazio?
- Comparado à versão anterior, o que mudou e por quê? Use `comparar_saidas.py`, na mesma pasta de scripts.

## 3. Segundo caminho

Recalcule 2 ou 3 totais importantes por outro caminho, sem reaproveitar as funções do pipeline: uma consulta SQL direta na fonte, uma soma simples ou um relatório oficial. Se os dois caminhos usam a mesma função, o mesmo erro passa nos dois.

Depois tente derrubar o resultado: escolha a premissa mais frágil e procure nos dados um caso que a contradiga. Faça isso uma vez, não em ciclos. Só chame um subagente se o usuário pedir ou se o erro for irreversível. Nesse caso, passe apenas a regra, a entrada e a saída, sem a sua conclusão.

## Entrega

```text
Veredito: CONFERE | NÃO CONFERE | INCOMPLETO
Linhas: <lidas → saída, com os motivos>
Totais: <pipeline x referência>
Não conferido: <o quê e por quê>
```

Diferença sem explicação é `NÃO CONFERE`, mesmo pequena. Não ajuste tolerância para fechar. Corrija com `debug-case`.
