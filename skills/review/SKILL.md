---
name: review
description: Revisa uma mudança em cinco eixos e separa o que bloqueia do que é melhoria leve. Use antes de um merge, depois de implementar ou corrigir um bug, ou quando pedirem revisão de código.
argument-hint: "[branch, commit ou arquivo]"
---

# Review

**Padrão de aprovação:** aprove quando a mudança melhora o código, mesmo sem ser perfeita. Não bloqueie porque você escreveria de outro jeito.

**Não há número certo de achados.** Nenhum achado é um resultado válido. Não invente um para preencher a resposta.

Só leitura: não corrija sem pedido. Funciona melhor em uma sessão que não escreveu o código. Chame o subagente `reviewer` só se o usuário pedir, com o diff e o spec, sem a sua opinião.

## 1. Entenda o contexto

O que a mudança pretende? Qual spec ou pedido ela atende? O que deve passar a acontecer? Confira com `git status --short` e `git rev-parse HEAD` se você está revisando o código certo.

Até umas 300 linhas é um tamanho bom. Perto de 1000, sugira dividir antes de revisar.

## 2. Comece pelos testes

Existem? Testam o comportamento, e não a implementação? Cobrem os casos de borda? Para saber se pegariam um erro, inverta uma condição da regra nova, rode a suíte e restaure o arquivo a partir de uma cópia. Se tudo continuar verde, falta um teste.

## 3. Percorra os cinco eixos

1. **Correção.** Atende ao spec? Trata nulo, vazio e limite? Trata o erro, e não só o caminho feliz? Em dados: join que duplica ou perde linha, tipo da chave, data e fuso, filtro no limite.
2. **Leitura e simplicidade.** Dá para entender sem o autor explicar? Os nomes dizem o que são? Dava para fazer com menos? A abstração se paga? Sobrou código morto?
3. **Arquitetura.** Segue o padrão do projeto? Duplica uma função que já existe? A refatoração reduz a complexidade ou só muda de lugar?
4. **Segurança.** Credencial ou dado real no código, log ou Git? SQL montado com valor externo? Dado de fora validado antes do uso? Veja `safe-data`.
5. **Desempenho.** Laço por linha, leitura sem limite, consulta sem filtro de partição? Veja `speed-up`.

## 4. Classifique

Antes de relatar, confira o achado contra quem chama o código, as validações e os testes. Se eles descartam o problema, descarte o achado. Separe o que já existia do que esta mudança causou.

| Classe | O que entra |
| --- | --- |
| **Bloqueante** | resultado errado, perda de dado, credencial exposta, spec não atendido, execução que quebra. Diga qual entrada causa qual problema. |
| **Mudança leve** | melhora o código, mas dá para seguir sem ela. O autor decide. |

Na dúvida entre as duas, é leve. Só é bloqueante se você consegue mostrar a falha. Gosto pessoal não entra em nenhuma. Comece pelo que mais importa e, em problema de estrutura, proponha a solução, não só a crítica.

## 5. Confira a verificação

Quais testes rodaram? Houve comparação de antes e depois? Aceite resultado, não afirmação.

## Entrega

```text
Veredito: PRONTO | PRONTO COM MELHORIAS | NÃO PRONTO

Bloqueantes:
- arquivo:linha: <problema> | <entrada → resultado errado> | <correção>

Mudanças leves:
- arquivo:linha: <sugestão e ganho>

Já existia antes: <só se for grave>
Não verifiquei: <o quê>
```

- **PRONTO:** nada a apontar.
- **PRONTO COM MELHORIAS:** só mudanças leves. Pode seguir sem fazê-las.
- **NÃO PRONTO:** pelo menos um bloqueante.

Omita as seções vazias.

## Depois da correção

Confira só os bloqueantes apontados e o que a correção mudou. Não procure de novo no resto. Resolvidos, o veredito passa a `PRONTO` ou `PRONTO COM MELHORIAS` e **a revisão acaba**. Mudança leve nunca abre outra rodada. Se um bloqueante continuar após a segunda correção, pare e leve a decisão ao usuário.

## Desculpas comuns

| Desculpa | Realidade |
| --- | --- |
| "Funciona, está bom" | Código que funciona mas é ilegível ou inseguro vira dívida. |
| "Os testes passam" | Teste é necessário, não suficiente. Não pega arquitetura, segurança nem clareza. |
| "Código de IA deve estar certo" | Precisa de mais atenção: parece confiante mesmo quando erra. |
| "A refatoração deixou mais limpo" | Se o leitor ainda guarda os mesmos conceitos, só mudou de lugar. |
| "Preciso apontar alguma coisa" | Achado fraco gasta tempo e esconde o que importa. |

## Sinais de alerta

- "Aprovado" sem evidência de que revisou.
- Achado sem classe, ou problema grave suavizado.
- Correção de bug sem teste de regressão.
- Nova rodada por causa de mudança leve.
