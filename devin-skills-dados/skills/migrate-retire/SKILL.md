---
name: migrate-retire
description: Troca ou desliga tabela, arquivo, script ou pipeline antigo sem quebrar quem usa. Use em migração de fonte, mudança de esquema ou remoção de algo legado.
argument-hint: "[o que sai] [o que entra]"
---

# Migrar e aposentar

Quase sempre alguém usa a saída antiga sem avisar. A ordem segura é: criar o novo, provar que é equivalente, mover quem usa e só então remover.

## 1. Descubra quem usa

Procure o nome da tabela, do arquivo e das colunas nos repositórios que você tem. Isso não encontra planilha, painel nem script na máquina de um colega. Entregue ao usuário a lista do que achou e uma mensagem curta para ele perguntar ao time quem mais usa.

Se ninguém usa e não há substituto a criar, vá para o passo 5.

## 2. Compare antes de trocar

Gere o antigo e o novo para o mesmo período:

```bash
python "$APPDATA/devin/scripts-dados/comparar_saidas.py" ANTIGA NOVA --chave CHAVE
```

Classifique cada diferença como **esperada** (com motivo), **bug do novo** ou **bug do antigo**. Bug do antigo é decisão do usuário: corrigir muda o número que as pessoas já conhecem.

Escolha mais de um período, incluindo um com problema conhecido e uma virada de mês ou ano.

## 3. Mude o esquema em etapas

Para renomear, mudar tipo ou remover coluna:

1. Acrescente a coluna nova e mantenha a antiga preenchida.
2. Mova quem usa.
3. Remova a antiga.

Nunca faça as três no mesmo passo. Em parquet, gere arquivo ou pasta nova; não sobrescreva o histórico. No Athena, confira se tipo e partição da tabela batem com os arquivos novos.

## 4. Mova um consumidor por vez

Depois de cada um, confira a saída dele. Deixe escrito como voltar atrás: qual arquivo, tabela ou commit restaurar. Se não der para voltar, pare e peça o ok.

## 5. Remova

Só com todos estes pontos resolvidos, e depois do ok explícito do usuário:

- [ ] Nenhum uso encontrado no código e nenhum apontado pelo time.
- [ ] Se há substituto, ele rodou por um ciclo completo sem diferença inexplicada.
- [ ] Cópia do dado antigo guardada, ou decisão registrada de descartar.
- [ ] Código, documentação e parâmetros do antigo listados para sair juntos.

Remova o código em um commit só dele, para o `git revert` funcionar. Apagar dado é uma ação separada, com a própria confirmação.

## Entrega

O que mudou, quem foi movido, diferenças aceitas com o motivo, como voltar atrás e o que ainda falta remover.
