---
name: simplify-code
description: Simplifica código que já funciona para ficar mais claro, sem mudar o comportamento. Use quando o código estiver difícil de ler ou manter, muito aninhado, repetido ou com camada desnecessária.
triggers:
  - model
---

# Simplificar

O objetivo não é ter menos linhas. É a pergunta: alguém novo no time entenderia isto mais rápido que o original?

**Não use** se o código já está claro, se você ainda não entende o que ele faz, se a versão simples fica mais lenta onde isso importa ou se ele será reescrito. Para legado sem testes ou notebook, use `refactor-legacy`.

## Princípios

1. **Preserve o comportamento.** Mesma saída, mesmos erros, mesmos efeitos. Na dúvida, não mude.
2. **Siga o projeto.** Copie o estilo do código vizinho, não o seu gosto.
3. **Claro antes de esperto.** Encadeamento longo de pandas vira etapas com nome.
4. **Não exagere.** Função que dá nome a um conceito ajuda. Juntar duas coisas simples em uma complexa não simplifica.
5. **Fique no que mudou.** Não refatore código fora da tarefa sem pedido.

## Processo

**1. Entenda antes de tocar.** Qual é a função deste código? Quem chama? Quais são os casos de borda? Por que foi escrito assim? Veja `git blame`. Se não sabe por que a cerca está ali, não a derrube.

**2. Procure sinais concretos.**

| Sinal | O que fazer |
| --- | --- |
| 3 ou mais níveis de `if` | sair cedo com `return` ou `raise` |
| Função com mais de 50 linhas | dividir por responsabilidade |
| Mesmo `if` em vários lugares | função com nome claro |
| `df2`, `temp`, `result` | nome que diz o conteúdo |
| Comentário que repete o código | apagar; manter o que explica o porquê |
| Trecho repetido | função comum |
| Código morto ou comentado | remover depois de confirmar que não é usado |
| Camada que só repassa | chamar direto |

**3. Uma simplificação por vez.** Mude e rode os testes, ou compare a saída:

```bash
python "$APPDATA/devin/scripts-dados/comparar_saidas.py" ANTES DEPOIS --chave CHAVE
```

Passou, siga. Falhou, desfaça e repense. Refatoração vai em commit separado de regra nova.

**4. Olhe o conjunto.** Ficou mesmo mais fácil? Se não, desfaça. Nem toda tentativa dá certo.

## Desculpas comuns

| Desculpa | Realidade |
| --- | --- |
| "Menos linhas é mais simples" | Uma linha densa pode ser pior que cinco claras. |
| "Aproveito e arrumo este outro" | Suja o diff e arrisca quebrar o que ninguém pediu. |
| "Essa camada pode ser útil depois" | Sem uso agora, é só complexidade. |
| "Refatoro junto com a regra nova" | Fica difícil revisar e desfazer. |

## Sinais de alerta

- Foi preciso mudar um teste para passar: o comportamento mudou.
- Tratamento de erro removido "para limpar".
- Muitas simplificações em um commit só.
