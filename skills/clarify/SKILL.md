---
name: clarify
description: Transforma um pedido vago em escopo fechado, com corte de MVP e casos de borda decididos, antes do spec. Use quando faltar objetivo, entrada, saída, regra ou limite do pedido, ou em projeto novo.
argument-hint: "[pedido e, se houver, caminho dos dados]"
---

# Entender o pedido

O erro mais caro é implementar a coisa errada e passar horas corrigindo caso de borda. Esta skill gasta poucas mensagens para evitar isso. Ela não escreve código nem spec: entrega um resumo confirmado, que vira a entrada do `spec`.

Não use em pedido pequeno e claro. Nesse caso, faça direto.

## 1. Descubra sozinho o que der

Antes de perguntar, leia só o necessário: o código citado, o `AGENTS.md` ou README e quem consome a saída. Se houver arquivo de dados, rode:

```bash
python "$APPDATA/devin/scripts-dados/perfil_dados.py" ARQUIVO --chave COLUNAS_DA_CHAVE
```

O script mostra nulos, duplicatas, formatos mistos e tipos, sem mostrar valores. Para fonte em banco, consulte o esquema e contagens agregadas, com filtro de partição.

Nunca pergunte o que o código ou o perfil respondem.

## 2. Pergunte tudo de uma vez

Uma única mensagem, com no máximo 6 perguntas, ordenadas pelo impacto na solução. Cada uma leva seu palpite, para o usuário responder "1 sim, 2 não":

```text
Entendi que você quer: <uma frase>.

1. <pergunta> Palpite: <resposta>, porque <motivo>.
2. ...
```

Priorize o que muda a solução: o que cada linha da saída representa, chave, regra de negócio, quem consome, e o que fica de fora. Se a resposta for "tanto faz", escolha e registre como premissa. Faça uma segunda rodada só se uma resposta abrir uma dúvida que mude a solução.

## 3. Decida os casos de borda agora

Liste só os casos que o perfil mostrou ou que são plausíveis na fonte. Proponha a decisão de cada um e deixe o usuário corrigir:

| Caso | Aparece nos dados? | Decisão |
| --- | --- | --- |
| Chave repetida | sim, 214 linhas | manter a mais recente por `data_atualizacao` |
| Valor nulo | sim, 3% | manter nulo e reportar a contagem |
| Coluna nova na fonte | não | falhar com mensagem clara |

Confira estes pontos quando couberem:

- **Chave e join:** repetição, nulo, tipo diferente entre os lados, registro sem par.
- **Valores:** vírgula decimal, negativo, zero, unidade, arredondamento.
- **Datas:** formato, fuso, limite do período incluído ou não, período sem dados.
- **Arquivo:** vazio, encoding, separador, aba do Excel, cabeçalho deslocado.
- **API e scraping:** paginação, limite de requisições, resposta parcial, página que mudou.

## 4. Corte o MVP

Separe o que precisa existir para o usuário entregar do que pode esperar. Se uma parte cara não muda a entrega, proponha adiar. Diga qual é a primeira fatia que produz uma saída real de ponta a ponta.

## 5. Feche

```text
Objetivo:
Entrada:
Saída: <formato, o que cada linha representa, chave>
Regras:
Casos de borda: <tabela acima>
Pronto quando: <checagem com resultado esperado>
MVP:
Depois:
Fora do escopo:
Premissas:
```

Peça a confirmação e pare. Com o ok, o resumo segue para o `spec`, ou direto para a implementação se a mudança for pequena. Não abra arquivo novo só para guardar o resumo.

## Sinais de erro

- Perguntar algo que está no código ou no perfil.
- Pergunta sem palpite.
- "Fora do escopo" vazio.
- "Pronto quando" sem um resultado que dê para checar.
