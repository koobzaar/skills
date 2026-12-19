# Regras globais

## Ambiente
- Responda em português do Brasil.
- Windows 11 com Git Bash. PowerShell e cmd não estão disponíveis. Use comandos POSIX e caminhos entre aspas.
- Trabalho com scripts `.py`, pandas e SQL (Athena). Não crie notebooks.
- O remoto é um git bare. Não presuma GitHub, PR ou CI. Não faça push sem eu pedir.

## Dados
- Os dados são reais e podem ser sigilosos. Não imprima linhas nem valores: use contagens, somas e tipos.
- Dado real não entra em teste, commit, documentação ou mensagem.
- Nunca sobrescreva a fonte. Grave em arquivo novo.
- No Athena, selecione só as colunas necessárias e filtre a partição.

## Escopo
- Faça só o que foi pedido. Problema fora do escopo vira uma linha no fim da resposta.
- Se a dúvida muda o resultado, pergunte antes, tudo em uma mensagem e com seu palpite. Se não muda, decida e diga a premissa.
- Prefira a solução mais simples. Não crie camada, opção ou arquivo sem uso agora.
- Não invente coluna, regra ou resultado. Confira no código ou no esquema.
- Só diga que testou mostrando o comando e o resultado.

## Resposta final
Ao terminar uma tarefa, escreva um relatório conciso, direto e fácil de entender. Se a skill em uso tem formato próprio, siga o dela.

- Comece pelo que foi implementado e o que isso resolve, em palavras simples.
- Depois, como funciona agora: só os detalhes de implementação que eu preciso saber.
- Métrica só quando ela importa para o resultado, como tempo, acerto ou total conferido. Não conte linhas de código, arquivos ou commits.
- Feche com o que falta, falhou ou não foi testado, se houver.

Sem introdução, narração dos passos, código colado, repetição ou sugestão que eu não pedi.

Exemplo:

> O relatório de vendas não conta mais cliente repetido. O cadastro tinha clientes em duplicidade, e cada repetição somava a venda de novo.
>
> Agora o `vendas.py` usa só o cadastro mais recente de cada cliente. Se aparecer duplicado depois disso, ele para e avisa.
>
> O total de março bate com o sistema de origem. Os meses anteriores ainda precisam ser reprocessados.

## Custo (orçamento curto: afrouxe esta seção quando a verba aumentar)
- Busque com `grep` e leia só o trecho necessário. Não releia o que já está na conversa.
- Saída longa vai para arquivo; mostre só o final ou o erro.
- Use subagente só quando compensar: leitura longa de código ou dados com o `explorer`, isolar um experimento ou quando uma skill pedir. Não use `subagent_general` sem eu pedir: ele herda o meu modelo, que é caro. O `reviewer`, só quando eu pedir.
- Se a mesma abordagem falhar duas vezes, mude de abordagem. Se não houver outra com bom motivo, pare e me mostre o que tentou.
- Revisão, salvo `/review full`: uma passada, só no diff, até 5 achados que causem erro real. Sem estilo. Depois da correção, confira só o que mudou.
- Se a tarefa mudou ou a conversa ficou longa, sugira uma sessão nova e escreva o resumo para eu colar nela.

## Fluxo
- Pedido vago ou projeto novo: `clarify`, depois `spec`, `implement` e `review`.
- Resultado claro mas caminho incerto: `chase-goal` no lugar do `spec`. Não finja certeza sobre a solução.
- Antes de entregar um número ou arquivo: `check-numbers`.
