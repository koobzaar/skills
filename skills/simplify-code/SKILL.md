---
name: simplify-code
description: Deixa mais simples um código que já funciona, sem mudar o resultado. Use quando o código estiver longo, repetido, muito aninhado ou com camada desnecessária.
triggers:
  - model
---

# Simplificar

Para código legado sem testes ou notebook, use `refactor-legacy`.

1. Entenda por que o código é assim antes de mexer. Na dúvida, veja `git log` ou pergunte.
2. Mexa só no que faz parte da tarefa.
3. Corte, nesta ordem: código morto, repetição real, aninhamento, função ou classe com um só uso que não ajuda a ler, nome confuso.
4. Prefira claro a curto. Encadeamento longo de pandas vira etapas com nome.
5. Prove que a saída não mudou, com os testes ou com `python "$APPDATA/devin/scripts-dados/comparar_saidas.py" ANTES DEPOIS --chave CHAVE`.

Se a versão nova não ficou mais fácil de ler, desfaça.
