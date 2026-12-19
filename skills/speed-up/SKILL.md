---
name: speed-up
description: Melhora o desempenho medindo antes e depois, e mantém só o que provou ganho. Use quando script, query ou pipeline estiver lento, usar memória demais ou custar caro, ou quando houver limite de tempo a cumprir.
triggers:
  - model
---

# Acelerar

Meça antes de otimizar. Sem medida é palpite, e palpite acrescenta complexidade sem ganho.

**Não use** sem evidência de que há um problema.

```text
medir → achar o gargalo → corrigir → medir de novo → proteger
```

## 1. Meça

Anote o tempo total e o de cada etapa, com dado real e comando repetível. Rode mais de uma vez para conhecer a variação normal.

## 2. Ache o gargalo

| Onde demora | Verifique |
| --- | --- |
| Leitura | colunas e linhas que ninguém usa; csv relido sempre em vez de parquet |
| pandas | `iterrows`, `apply` por linha, `concat` dentro de laço |
| Join | chave repetida que multiplica linhas |
| Memória | tudo carregado de uma vez, texto repetido, cópias |
| Athena | `SELECT *`, sem filtro de partição, muitos arquivos pequenos |
| API ou modelo | uma chamada por linha, sem lote, paralelismo ou cache |

## 3. Corrija só isso

Uma mudança por vez. Três juntas dão um número que não explica nada.

Cache só para o que é caro e muito relido. Tudo que muda a resposta entra na chave, e diga quando ele vence.

## 4. Mantenha ou desfaça

Meça do mesmo jeito: mesmo comando, mesma entrada, mesmas condições.

| Resultado | Ação |
| --- | --- |
| Ganho maior que a variação, saída igual | mantenha, com os números no commit |
| Dentro da variação | **desfaça** |
| Pior | desfaça |
| Mais rápido, mas a saída mudou ou um teste quebrou | desfaça |

"Não ajudou, mas não atrapalha" é para desfazer: você mantém esse código para sempre. Confira a saída:

```bash
python "$APPDATA/devin/scripts-dados/comparar_saidas.py" ANTES DEPOIS --chave CHAVE
```

Registre toda tentativa, inclusive as desfeitas, para ninguém repetir: ideia, antes → depois, decisão, motivo.

## 5. Proteja

Deixe o tempo por etapa no log (`pipeline-logs`). Se existe um limite, faça o script avisar quando passar dele.

## Desculpas comuns

| Desculpa | Realidade |
| --- | --- |
| "Essa otimização é óbvia" | Se não mediu, não sabe. |
| "É só colocar cache" | Em chamada barata, não ganha nada e traz dado velho. |
| "Já escrevi, vou deixar" | A medida não liga para o tempo que você gastou. |

## Verificação

- [ ] Há números de antes e depois, medidos do mesmo jeito.
- [ ] O ganho é maior que a variação.
- [ ] A saída é a mesma e os testes passam.
- [ ] O que não ajudou foi desfeito.
