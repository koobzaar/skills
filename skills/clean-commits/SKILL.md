---
name: clean-commits
description: Organiza o trabalho no Git em commits pequenos, completos e bem descritos. Use ao fazer commit, criar branch, resolver conflito, separar mudanças misturadas ou escrever a mensagem.
triggers:
  - model
---

# Commits limpos

Commit é ponto de salvamento, branch é área de teste e histórico é documentação.

Faça commit quando o usuário ou a skill em uso autorizar. Push, só se o usuário pedir.

## Princípios

1. **Cedo e sempre.** Cada passo que funciona ganha um commit. Se o próximo quebrar, volte a ele.
2. **Um assunto por commit.** Refatoração, formatação e regra nova não se misturam.
3. **A mensagem diz o porquê.** O diff já mostra o quê.

   ```text
   fix: usa só o cadastro mais recente no join

   Cliente repetido multiplicava as vendas do mês.
   ```

   Siga o estilo de `git log --oneline -10`. Sem padrão, use `feat`, `fix`, `refactor`, `test`, `docs` ou `chore`. "Ajustes" não é mensagem. Dado real também não entra.
4. **Tamanho.** Perto de 100 linhas é fácil de revisar; perto de 1000, divida.
5. **Branch curta,** de 1 a 3 dias, saindo da principal: `feature/...`, `fix/...`, `refactor/...`. A principal sempre funciona.

## Antes de cada commit

```bash
git status --short
git diff --staged --stat
git diff --staged -i -G'password|senha|secret|api_key|token' --name-only
```

O último mostra só nomes de arquivo. Se aparecer algo, confira antes de seguir. Rode os testes. Adicione arquivo por arquivo, não `git add .`. Dado, saída, `.env` e temporário ficam no `.gitignore`.

## Conflito

Entenda os dois lados antes de escolher. Se a regra de negócio diverge, pergunte.

## Não faça sem autorização

`reset --hard`, `clean`, `push --force` ou reescrever histórico compartilhado.

## Desculpas comuns

| Desculpa | Realidade |
| --- | --- |
| "Faço o commit quando terminar" | Commit gigante não dá para revisar nem desfazer. |
| "A mensagem não importa" | Daqui a três meses é o que explica a mudança. |
| "Divido depois" | Depois fica mais difícil. Divida agora. |

## Verificação

- [ ] Um assunto só, com o motivo na mensagem.
- [ ] Testes passaram.
- [ ] Sem credencial, dado real ou arquivo gerado.
