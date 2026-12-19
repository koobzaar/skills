---
name: pipeline-logs
description: Instrumenta o pipeline para que dê para saber o que aconteceu sem abrir o código. Use ao criar ou alterar ETL, carga ou coleta, ao acrescentar nova tentativa ou chamada externa, ou quando uma falha demorou a ser explicada.
triggers:
  - model
---

# Logs do pipeline

Log se escreve junto com o código, como teste. Sem ele, o primeiro erro vira arqueologia.

**Não use** para falha acontecendo agora (`debug-case`) nem para lentidão já medida (`speed-up`).

## 1. Comece pelas perguntas

Escreva de 2 a 4 perguntas que alguém fará quando der problema:

```text
1. Rodou até o fim? Onde parou?
2. Quantas linhas entraram, saíram e foram descartadas, e por quê?
3. A fonte demorou mais ou veio diferente?
```

Cada log responde a uma delas. Sem pergunta, é ruído.

## 2. Registre eventos, não frases

Nome fixo e campos, para dar para buscar e comparar:

```python
# Ruim
print(f"Processei {n} linhas do arquivo {arq} e deu certo")

# Bom
log.info("leitura_fim execucao=%s fonte=vendas linhas=%d segundos=%.1f", execucao, n, s)
```

Use `logging` e o padrão do projeto.

- **Identificador da execução** em toda linha, para separar uma rodada da outra.
- **De onde partiu,** se o mesmo script roda à mão, agendado ou em reprocesso.
- **Por etapa:** nome, linhas que entraram e saíram, duração.
- **No início,** parâmetros e fonte. **No fim,** situação e caminho da saída.

| Nível | Quando |
| --- | --- |
| `error` | falhou; alguém precisa agir |
| `warning` | contornou, mas merece atenção, como nova tentativa ou linha descartada |
| `info` | etapa importante concluída |
| `debug` | detalhe, desligado por padrão |

**Nunca** registre senha, token, dado pessoal ou linha de dado. Escolha os campos; não grave o registro inteiro.

## 3. Falhe de forma visível

- Entrada vazia, coluna faltando ou chave repetida: pare com erro que diga o esperado e o que veio.
- Não engula exceção. O script termina com código diferente de 0 quando falha.
- Nova tentativa só para falha temporária, com limite, espera e registro.
- Grave em arquivo temporário e renomeie no fim, para não deixar saída pela metade.

## 4. Alerte sobre o efeito

Se houver alerta, use o que o usuário sente, como "saída de hoje não foi gerada" ou "linhas caíram pela metade". Cada um precisa de uma ação. Se a resposta é "ignora, volta sozinho", apague.

## 5. Teste o log

Provoque um erro e veja se dá para achar a causa **só pelo log**. Confira se não vazou dado.

## Desculpas comuns

| Desculpa | Realidade |
| --- | --- |
| "Ponho log depois que funcionar" | O "depois" chega junto com o primeiro erro. |
| "Quanto mais log, melhor" | Três eventos que dá para buscar valem mais que trezentas frases. |
| "`print` resolve por enquanto" | Não tem nível, hora nem filtro. |
