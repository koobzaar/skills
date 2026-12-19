---
name: clean-commits
description: Organiza commits pequenos e com mensagem clara. Use ao fazer commit, separar mudanças misturadas, criar branch ou resolver conflito.
triggers:
  - model
---

# Commits limpos

Só faça commit se o usuário ou a skill em uso pedir. Push, só se o usuário pedir.

1. Veja `git status` e `git diff --stat`. Adicione arquivo por arquivo, nunca `git add .`.
2. Confira o que entrou com `git diff --cached --stat`. Dado, saída, credencial e arquivo temporário ficam fora.
3. Um assunto por commit. Refatoração separada de mudança de regra.
4. Siga o estilo de `git log --oneline -10`. A mensagem diz o que mudou e por quê, sem dado real.

Em conflito, entenda os dois lados antes de escolher. Se a regra de negócio diverge, pergunte. Não use `reset --hard`, `push --force` ou `clean` sem autorização.
