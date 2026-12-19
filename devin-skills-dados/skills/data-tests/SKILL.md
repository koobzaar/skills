---
name: data-tests
description: Escreve poucos testes que pegam erros reais em pandas e SQL, e separa teste de código de validação dos dados. Use ao criar ou alterar transformação, join, agregação ou parsing, ou ao cobrir código sem testes.
argument-hint: "[arquivo ou função]"
---

# Testes de dados

O objetivo é proteger as regras com o mínimo de testes. Cada um custa tokens para escrever e tempo para manter.

## Teste ou validação?

| Problema | Onde tratar |
| --- | --- |
| A lógica pode estar errada | Teste no pytest, com dado pequeno inventado |
| O dado pode chegar diferente | Validação dentro do script, em toda execução |

Teste que lê o arquivo real e procura nulo não testa código nenhum. Transforme em validação:

```python
repetidas = df["id"].duplicated().sum()
if repetidas:
    raise ValueError(f"{repetidas} ids repetidos em vendas")
```

Em join, declare a cardinalidade: `a.merge(b, on="id", how="left", validate="many_to_one")`.

## O que testar

Teste join, agregação, filtro com limite, parsing, deduplicação, regra de negócio e bug que já aconteceu. Não teste leitura de arquivo, renomeação de coluna nem o próprio pandas.

Comece com até 3 testes por mudança, escolhidos pelo estrago que o erro causaria. Precisa de mais? Liste cada um com "protege contra: ..." e pergunte. Antes de criar, veja se um teste existente aceita mais um caso.

## Como escrever

1. **Teste primeiro.** Rode e veja falhar pelo motivo certo. Em código legado que já funciona, altere a regra de propósito para confirmar que o teste a pega, depois desfaça.
2. **Dado de 3 a 8 linhas**, escrito no próprio teste, com o caso de borda dentro.
3. **Esperado calculado à mão.** Copiar a saída do próprio código congela o bug.
4. **Compare a tabela inteira** com `pd.testing.assert_frame_equal`. Se a ordem não importa, ordene os dois lados.
5. **Sem data de hoje.** Passe a data como parâmetro.

```python
def test_receita_ignora_cancelada_e_inclui_ultimo_dia():
    vendas = pd.DataFrame({
        "data": pd.to_datetime(["2026-01-05", "2026-01-31", "2026-01-10"]),
        "valor": [100.0, 50.0, 999.0],
        "status": ["ok", "ok", "cancelada"],
    })
    esperado = pd.DataFrame({"mes": ["2026-01"], "receita": [150.0]})
    pd.testing.assert_frame_equal(receita_mensal(vendas), esperado)
```

Casos da mesma regra vão em `@pytest.mark.parametrize`. Para leitura e gravação, use `tmp_path` com arquivo pequeno de verdade, não mock.

## SQL do Athena

Não dá para rodar Athena no teste, e cada consulta cobra pelos dados lidos. Deixe no SQL o filtro e a seleção, e em pandas a regra que precisa de teste. Se a regra tiver de ficar no SQL, confira com contagens antes e depois em uma partição pequena. Um banco local ajuda, mas o dialeto difere: não trate o resultado como prova.

## Regras

- Nunca enfraqueça, pule ou regenere um teste para ele passar. Se o teste parece errado, pare e explique.
- Dado real ou sigiloso não entra em teste, nem mascarado pela metade.
- Durante o trabalho, rode só o teste afetado (`pytest -q caminho::teste`). Rode a suíte inteira uma vez, no fim.
- Mostre o comando e a linha final do pytest. Sem isso, não diga que testou.
