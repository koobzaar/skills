---
name: data-tests
description: Conduz o desenvolvimento por testes, escrevendo primeiro o teste que falha e depois o código. Use ao criar ou mudar regra, transformação, join ou parsing, corrigir bug ou cobrir código sem testes.
argument-hint: "[arquivo ou função]"
---

# Testes de dados

Teste é prova. "Parece certo" não é pronto.

**Não use** em mudança de configuração, documentação ou texto, sem efeito no comportamento.

## Antes

Descubra como **este** projeto testa: comando, pasta, nomes e padrão dos testes vizinhos. Rode só o teste afetado durante o trabalho e a suíte no fim.

## O ciclo

1. **Vermelho.** Escreva o teste e veja falhar pelo motivo certo. Teste que passa de primeira não prova nada.
2. **Verde.** Escreva o mínimo de código para passar.
3. **Limpe.** Melhore nomes e repetição, com o teste verde a cada passo.

**Bug:** não comece pela correção. Comece pelo teste que reproduz o bug, veja falhar, corrija, veja passar e rode a suíte.

**Código legado que já funciona:** escreva o teste, quebre a regra de propósito para ver se ele acusa e desfaça.

## Teste ou validação?

| Problema | Onde tratar |
| --- | --- |
| A lógica pode estar errada | teste, com dado pequeno inventado |
| O dado pode chegar diferente | validação no script, em toda execução |

```python
repetidas = df["id"].duplicated().sum()
if repetidas:
    raise ValueError(f"{repetidas} ids repetidos em vendas")
```

Em join, declare o esperado: `a.merge(b, on="id", how="left", validate="many_to_one")`.

## O que testar

Todo comportamento novo ganha um teste: join, agregação, filtro com limite, parsing, deduplicação, regra de negócio e bug que já aconteceu. Não teste o pandas nem código sem regra. A maioria deve ser pequena, sem rede nem banco. Alguns usam arquivo de verdade em `tmp_path`, e um cobre o caminho completo.

## Como escrever

- **Teste o resultado, não o caminho.** Confira a tabela que sai, não quais funções foram chamadas.
- **Cada teste conta a história sozinho.** Repetir um pouco de dado é melhor que esconder em função auxiliar.
- **Um comportamento por teste,** com nome que diz a regra.
- **Use o código real.** Mock só para o que é lento ou externo, como uma API.
- **Calcule o esperado à mão.** Copiar a saída do código congela o bug.
- **Passe a data como parâmetro.** Não use a de hoje.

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

**Athena:** não roda em teste e cobra pelos dados lidos. Deixe no SQL o filtro e a seleção, e em pandas a regra que precisa de teste. Se a regra ficar no SQL, confira contagens em uma partição pequena.

Dado real nunca entra em teste.

## Desculpas comuns

| Desculpa | Realidade |
| --- | --- |
| "Escrevo os testes depois" | Não escreve. E teste feito depois testa a implementação. |
| "É simples demais para testar" | O simples complica. O teste registra o esperado. |
| "Testei à mão" | Amanhã a mudança quebra e ninguém percebe. |
| "É só um protótipo" | Protótipo vira produção. |

## Sinais de alerta

- Teste que passou na primeira vez.
- "Tudo passou" sem nenhum teste ter rodado.
- Teste pulado, enfraquecido ou regenerado para passar.
- Correção de bug sem teste.

## Verificação

- [ ] Todo comportamento novo tem teste.
- [ ] O teste do bug falhava antes da correção.
- [ ] A suíte passa, com o comando do projeto, e nada foi pulado.
