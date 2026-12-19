---
name: speed-up
description: Encontra e corrige lentidão medindo antes e depois. Use quando script, query ou pipeline estiver lento, usar memória demais ou custar caro no Athena.
triggers:
  - model
---

# Acelerar

1. **Meça por etapa** (leitura, transformação, chamadas externas, gravação) e anote o tempo total. Não otimize por palpite.
2. **Ataque só a etapa mais lenta.** Suspeitos comuns:

   | Etapa | Verifique |
   | --- | --- |
   | Leitura | colunas e linhas que ninguém usa; csv relido sempre, em vez de parquet |
   | pandas | `iterrows`, `apply` por linha, `concat` dentro de laço |
   | Join | chave duplicada que multiplica linhas |
   | Athena | `SELECT *`, sem filtro de partição, muitos arquivos pequenos |
   | API ou modelo | uma chamada por vez, sem lote, paralelismo ou cache |

3. **Mude uma coisa e meça de novo** com a mesma entrada. Ganho pequeno que complica o código: desfaça.
4. **Confira que a saída continua igual** com `python "$APPDATA/devin/scripts-dados/comparar_saidas.py" ANTES DEPOIS --chave CHAVE`.

Paralelismo em API respeita o limite do serviço. Informe tempo antes e depois.
