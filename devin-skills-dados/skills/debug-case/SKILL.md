---
name: debug-case
description: Investiga erro ou número errado em pipeline, do relato até a causa raiz e o teste de regressão. Use quando alguém mandar um caso que quebrou, um script falhar ou um total não bater.
argument-hint: "[relato, mensagem de erro ou caso]"
---

# Depurar um caso

O relato costuma chegar por chat e incompleto. Corrigir só aquele caso faz o próximo aparecer na semana seguinte. Procure a causa e todos os casos iguais.

## 1. Traduza o relato

Escreva em três linhas: entrada, resultado obtido, resultado esperado. Se o esperado não estiver claro, pergunte antes de mexer, porque pode não ser bug. Peça também o arquivo ou período e a versão do script, se fizerem falta.

## 2. Reproduza

Rode com a mesma entrada e grave a saída em pasta separada. Se não reproduzir, não corrija por palpite: compare versão do código, arquivo de entrada e versão das bibliotecas, e diga o que falta.

## 3. Localize pela metade

Acompanhe o caso etapa por etapa, só com contagem de linhas, soma e presença da chave. Comece pelo meio do pipeline e descarte metade a cada checagem.

| Sintoma | Suspeite primeiro de |
| --- | --- |
| Total maior que o esperado | join com chave repetida, arquivo lido duas vezes |
| Total menor ou linhas sumindo | `inner join`, filtro, `groupby` que descarta chave nula, `NOT IN` com nulo no SQL |
| Registro sem correspondência | tipo da chave, zero à esquerda, espaço, maiúscula |
| Valor 100 ou 1000 vezes errado | vírgula decimal, separador de milhar, unidade |
| Diferença de um dia ou um mês | fuso, dia e mês trocados, limite do período |
| Inteiro virou decimal | nulo na coluna |
| Funciona com um arquivo e não com outro | encoding, separador, coluna nova, aba |
| Começou a falhar sem mudança no código | fonte mudou, biblioteca atualizou, credencial venceu |

Para código que funcionava antes, use `git log -p -- ARQUIVO` ou `git bisect`.

Faça uma hipótese por vez e diga qual resultado a derrubaria. Depois de duas hipóteses derrubadas sem avanço, pare e mostre o que já foi descartado.

## 4. Reduza e escreva o teste

Monte o menor exemplo que falha, em geral de 2 a 5 linhas, com valores inventados. Nunca copie dado real para o teste. Rode o teste **antes** da correção e confirme que ele falha pelo motivo certo.

## 5. Corrija a causa

Corrija onde o erro nasce. `drop_duplicates()` no fim, `fillna(0)` e `except: pass` costumam esconder a causa. Faça a menor mudança possível, sem refatorar junto.

## 6. Procure os irmãos

- Conte quantas linhas da entrada real têm o mesmo problema.
- Procure o mesmo padrão no resto do código com `grep`.
- Se a causa foi a fonte chegar diferente, acrescente uma validação na leitura que falhe com mensagem clara.
- Diga se alguma saída já entregue precisa ser reprocessada.

## Entrega

Feche com um texto curto, pronto para responder no chat:

```text
Causa:
Afetava: <quantos registros e qual período>
Correção:
Precisa reprocessar: <sim ou não, o quê>
Teste: <comando e resultado>
```
