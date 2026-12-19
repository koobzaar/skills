---
name: pipeline-logs
description: Coloca logs e checagens que mostram o que o pipeline fez e onde falhou. Use ao criar ou alterar script de ETL, carga ou coleta que roda mais de uma vez.
triggers:
  - model
---

# Logs do pipeline

Quem ler o log precisa saber se funcionou, quanto passou e onde parou.

1. Use `logging`, não `print`. Siga o padrão do projeto se houver.
2. Registre por etapa: nome, linhas que entraram e saíram, duração. No início, os parâmetros e a fonte; no fim, o caminho da saída.
3. Pare com erro claro quando a entrada vier vazia, faltar coluna ou a chave duplicar. Diga o que era esperado e o que veio.
4. Não engula exceção. `except` só para tratar um erro previsto, e registrando.
5. Nova tentativa só para falha temporária de rede, com limite e espera.
6. Grave em arquivo temporário e renomeie no fim, para não deixar saída pela metade.

Nada de dado real ou credencial no log.
