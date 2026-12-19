---
name: spec
description: Escreve o spec e depois o plano em tarefas, com aprovação em cada etapa, antes de qualquer código. Use ao começar projeto ou funcionalidade, quando a mudança tocar vários arquivos, envolver decisão de arquitetura ou passar de 30 minutos de trabalho.
argument-hint: "[pedido ou resumo da clarify]"
---

# Spec e plano

O spec é o acordo sobre o que será feito, por quê e como se sabe que acabou. Código sem spec é palpite.

**Não use** em correção de uma linha ou mudança clara e pequena. Se ninguém sabe qual solução funciona, use `chase-goal`. Se o pedido está vago, comece por `clarify`.

```text
SPEC → aprovação → PLANO → aprovação → /implement
```

Não avance sem a aprovação da etapa atual.

## 0. Confira o tamanho

Se o pedido junta partes que poderiam ser entregues e testadas sozinhas, proponha antes um mapa curto: parte, responsabilidade, do que depende e ordem. Aprovado o mapa, faça um spec por parte.

## 1. Spec

Mostre o que está supondo antes de escrever:

```text
ESTOU SUPONDO:
1. A saída é um parquet por mês.
2. Cliente repetido fica com o cadastro mais recente.
→ Corrija agora ou sigo com isso.
```

Troque pedido vago por critério que se confere. "Deixar mais rápido" vira "roda março em menos de 5 minutos, com a mesma saída".

Salve em `specs/<nome>.md`:

```markdown
# Spec: <nome> — V1

Situação: rascunho

## Objetivo
<o que, por quê, para quem>

## Entrada e saída
<fonte, formato, o que é uma linha, chave>

## Regras e casos de borda
- <caso>: <decisão>

## Comandos
<rodar, testar, conferir: completos>

## Estrutura e estilo
<onde fica cada coisa; um trecho real do padrão a seguir>

## Testes
<o que será testado e onde>

## Limites
- Sempre: <...>
- Perguntar antes: <...>
- Nunca: <...>

## Pronto quando
- <condição específica que dá para testar>

## Fora do escopo (adiado)
- <ideia: por que ficou para depois>

## Em aberto
- <dúvida para o usuário>
```

Escreva só o que informa. Mudança simples cabe em poucas linhas, mas precisa do "Pronto quando".

**Pare aqui.** Resuma, liste o que está em aberto, peça a aprovação e encerre o turno. Não escreva o plano nem código na mesma resposta.

## 2. Plano

Com o spec aprovado, só leia. Para leitura longa, dê ao subagente `explorer` uma pergunta fechada e confira os trechos que ele citar. Veja o que depende do quê e acrescente ao mesmo arquivo:

```markdown
## Plano
<abordagem em poucas linhas e decisões importantes com o motivo>

### Tarefas
- [ ] 1. <resultado>
  - Aceite: <o que precisa ser verdade>
  - Conferir: <comando e resultado esperado>
  - Depende de: <tarefa ou nada>
  - Arquivos: <quais>

### Ponto de checagem, depois das tarefas 1 a 3
- [ ] Testes passam e a saída de ponta a ponta confere

### Riscos
- <risco: o que fazer>
```

- **Corte na vertical:** cada tarefa entrega um caminho que funciona, da entrada à saída. Não faça toda a leitura, depois toda a transformação, depois toda a gravação.
- **O mais arriscado primeiro,** para falhar cedo.
- **Até uns 5 arquivos por tarefa.** Se o título tem "e", são duas.
- **Ponto de checagem** a cada 2 ou 3 tarefas.
- Não substitua um plano com tarefas abertas sem perguntar.

Pare de novo e peça a aprovação. Com o ok, mude a situação para `aprovado`.

## Mantenha vivo

Se uma decisão mudar, atualize o spec antes do código. Ideia nova no meio do caminho vai para "Fora do escopo (adiado)", não para esta versão. Depois de entregue, mudança nova ganha um spec curto próprio: hoje, depois, pronto quando e o que não pode mudar.

## Desculpas comuns

| Desculpa | Realidade |
| --- | --- |
| "É simples, não precisa de spec" | Não precisa de spec longo. Duas linhas com critério de aceite bastam. |
| "Escrevo depois do código" | Isso é documentação. O valor está em esclarecer antes. |
| "Os requisitos vão mudar" | Por isso o spec é vivo. Desatualizado ainda é melhor que nenhum. |
| "A ideia é boa, já coloco nesta versão" | É assim que a V1 atrasa. Registre como adiada. |
| "As tarefas são óbvias" | Escrever mostra dependência escondida e caso esquecido. |

## Verificação

- [ ] Todo "Pronto quando" pode ser testado e pode falhar.
- [ ] Toda tarefa tem aceite e conferência, na ordem das dependências.
- [ ] O que ficou de fora está escrito.
- [ ] O usuário aprovou o spec e o plano, cada um em um turno posterior.
