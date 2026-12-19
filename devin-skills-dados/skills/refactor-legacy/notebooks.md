# De notebook para script

## Extrair

```bash
python "$APPDATA/devin/scripts-dados/extrair_notebook.py" analise.ipynb analise_bruto.py
```

O script não executa nada e ignora as saídas das células. O `.py` gerado é material de leitura, não o resultado final. Se o aviso `PARECE CREDENCIAL` aparecer, avise o usuário antes de qualquer commit: a credencial também está no arquivo extraído.

## O que cada aviso significa

| Aviso | Por que importa | O que fazer |
| --- | --- | --- |
| `FORA DE ORDEM` | O resultado que o time conhece veio de outra sequência de células | Pergunte qual ordem vale; não presuma a de cima para baixo |
| `ESTADO OCULTO ... só é definido na célula N` | O notebook só funciona porque a célula de baixo rodou antes | Reordene seguindo a dependência |
| `ESTADO OCULTO ... não é definido em lugar nenhum` | A variável vinha de uma célula apagada ou do ambiente | Pergunte a origem; não invente um valor |
| Sem registro de execução | Pode ser rascunho ou célula abandonada | Confirme se faz parte do resultado |
| Comandos de notebook | `%sql`, `!pip` e `%run` não existem em script | Troque pelo equivalente em Python ou por dependência declarada |

Há um risco que o extrator não acusa: uma célula como `df = df[df.x > 0]` ou `total = total * 1.1` pode ter sido rodada mais de uma vez. Se o resultado antigo não bater, suspeite disso.

## Obter o baseline

Prefira, nesta ordem:

1. O arquivo que o notebook gravou e que o time usa.
2. O notebook executado do zero, de cima para baixo, em uma cópia.
3. O `.py` extraído, corrigido só o bastante para rodar.

Se 1 e 2 derem resultados diferentes, o notebook depende de estado oculto. Mostre a diferença e pergunte qual é o certo antes de refatorar.

## O que fica e o que sai

- **Fica:** leitura, regras, gravação e as conferências que alguém realmente olha.
- **Sai:** `head()`, `display`, gráfico exploratório, célula comentada, tentativa antiga.
- **Vira checagem:** célula que só olhava `shape`, nulo ou duplicata. Transforme em `raise ValueError` com mensagem clara, se a regra valer sempre.
- **Vira comentário:** texto que explica uma regra de negócio. Texto que só narra o código sai.

## Formato do script

```python
"""O que o script faz, em uma frase.

Uso: python receita_mensal.py --entrada vendas.parquet --saida receita.parquet
"""
import argparse

import pandas as pd


def calcular_receita(vendas: pd.DataFrame) -> pd.DataFrame:
    ...


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--entrada", required=True)
    ap.add_argument("--saida", required=True)
    args = ap.parse_args()
    calcular_receita(pd.read_parquet(args.entrada)).to_parquet(args.saida, index=False)


if __name__ == "__main__":
    main()
```

Siga o padrão do repositório se ele já tiver um. Apague o `_bruto.py` no fim. O notebook original só sai com o ok do usuário.
