---
name: refactor-legacy
description: Refatora código legado ou transforma notebook (.ipynb) em script, provando que a saída não mudou. Use quando o código não tem testes, está confuso ou nasceu em notebook.
argument-hint: "[caminho do script ou notebook]"
---

# Refatorar legado sem mudar o resultado

Código legado sem teste só tem uma especificação confiável: a saída que ele produz hoje. Guarde essa saída primeiro e compare a cada passo.

**Refatorar não muda resultado.** Bug encontrado no caminho vai para uma lista. O usuário decide se corrige depois, em commit separado.

## 1. Mapeie

Se a origem for notebook, leia [notebooks.md](notebooks.md) e extraia o código antes. Não leia o `.ipynb` direto: as saídas embutidas gastam tokens e podem expor dado sigiloso.

Levante em poucas linhas: entradas, saídas, quem consome, etapas na ordem real e dependências externas. Se o legado passar de uns 10 arquivos, use um subagente de exploração (`subagent_explore`) com perguntas fechadas, como "quais arquivos gravam `receita.parquet` e em que linha?". Abaixo disso, leia direto.

## 2. Congele a saída atual

1. Fixe a entrada: uma cópia local ou um recorte que passe por todas as regras, fora do Git.
2. Remova o que varia a cada execução: data atual, amostra aleatória, consulta a tabela que muda.
3. Rode o código antigo e guarde a saída em uma pasta ignorada pelo Git, como `.baseline/`.
4. Rode de novo e compare as duas. Se diferirem, ache a causa antes de seguir.

```bash
python "$APPDATA/devin/scripts-dados/comparar_saidas.py" .baseline/saida.parquet nova/saida.parquet --chave id
```

Se houver várias etapas, guarde também as saídas intermediárias principais. Elas mostram onde a diferença nasceu.

Se o código antigo não roda, pare e diga o que falta. Sem baseline não há como provar que nada mudou, e o usuário precisa decidir se aceita isso.

## 3. Entenda antes de apagar

Trecho estranho costuma ter motivo: cliente especial, mês com problema, correção manual. Antes de remover, procure a razão no código e no `git log`. Sem razão encontrada, meça quantas linhas ele afeta e pergunte.

## 4. Mude em passos pequenos

Ordem que costuma funcionar:

1. Mover caminhos, datas e parâmetros fixos para o início ou para argumentos.
2. Separar leitura, transformação e gravação. A transformação recebe e devolve DataFrame.
3. Dar nome às etapas, uma função por regra.
4. Remover código morto e duplicado.
5. Só então trocar laço por operação vetorizada, se a lentidão atrapalhar.

A cada passo, rode a comparação. `IGUAIS`: commit. `DIFERENTES`: desfaça ou explique antes de continuar. Não acumule passos sem comparar.

Escreva o mínimo. Sem classe, configuração ou camada que só tem um uso. Um script de 200 linhas claro é melhor que seis módulos.

## 5. Proteja

Com a estrutura pronta, use `data-tests` para cobrir as regras que ficaram em funções puras. O baseline usa dado real e não vai para o Git; os testes usam dado sintético e vão.

## Entrega

- Resultado da comparação final, com o comando.
- O que mudou na estrutura, em até 5 linhas.
- Bugs e suspeitas encontrados e **não** corrigidos, com arquivo e linha.

## Sinais de erro

- Reescrever tudo do zero e comparar só no fim.
- Aumentar a tolerância ou ignorar uma coluna para a comparação passar, sem o usuário saber.
- Corrigir bug junto com a refatoração.
- Dizer "comportamento preservado" sem mostrar a comparação.
