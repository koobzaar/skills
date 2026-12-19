---
name: small-steps
description: Divide a mudança em passos pequenos que rodam e podem ser conferidos. Use ao alterar mais de um arquivo ou escrever muito código de uma vez, fora da implement.
triggers:
  - model
---

# Passos pequenos

Se a `implement` estiver em uso, siga os passos dela.

1. Comece pela parte mais incerta ou pela menor fatia que vai da entrada à saída.
2. Faça uma mudança lógica por vez. Não misture correção, refatoração e regra nova.
3. Rode a cada passo, com uma amostra pequena dos dados. Só siga se funcionar.
4. Quebrou: volte ao último ponto que rodava em vez de empilhar remendo.

Não deixe para rodar tudo no final.
