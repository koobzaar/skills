---
name: migrate-retire
description: Conduz a troca ou o desligamento de tabela, arquivo, script ou pipeline antigo sem quebrar quem usa. Use ao migrar fonte, renomear ou remover coluna, juntar duplicados ou decidir se algo legado fica ou sai.
argument-hint: "[o que sai] [o que entra]"
---

# Migrar e aposentar

Código é custo, não patrimônio: o valor está no que ele entrega. Mas, com usuários suficientes, alguém depende até do bug. Por isso não basta avisar; é preciso mover quem usa.

## 1. Decida se vale

1. O antigo ainda faz algo que só ele faz? Se sim, mantenha.
2. Quem usa? Conte.
3. Existe substituto? Se precisa e não existe, crie primeiro.
4. Quanto custa mover cada um, e quanto custa manter os dois?

Procure o nome da tabela, do arquivo e das colunas nos repositórios. Isso não encontra planilha, painel nem script de colega. Escreva uma mensagem curta para o usuário perguntar ao time.

Migração opcional é o padrão. Prazo obrigatório, só com risco real, e com ajuda para quem precisa mudar.

## 2. Prove o substituto

Ele cobre todos os usos importantes e já rodou de verdade, não só em teoria. Compare vários períodos, com virada de mês ou ano:

```bash
python "$APPDATA/devin/scripts-dados/comparar_saidas.py" ANTIGA NOVA --chave CHAVE
```

Classifique cada diferença: esperada, bug do novo ou bug do antigo. Bug do antigo é decisão do usuário, porque corrigir muda um número que as pessoas conhecem.

## 3. Avise

O que sai, o que entra, por quê, até quando e como mudar, com exemplo. Se a infraestrutura é sua, mover os usuários também é.

## 4. Mova um por vez

Para cada um: ache os pontos de uso, troque, confira a saída, tire a referência antiga. Rode os dois lado a lado enquanto durar. Se ajudar, mantenha a saída no formato antigo gerada a partir do novo até todos mudarem.

### Mudança de coluna: expandir, migrar, contrair

Nunca renomeie no lugar:

1. **Expandir:** acrescente a coluna nova e mantenha a antiga.
2. **Migrar:** preencha as duas, complete o histórico em partes e mova a leitura.
3. **Contrair:** depois, em uma etapa só para isso, remova a antiga.

Em parquet, grave em pasta nova, sem sobrescrever o histórico. No Athena, confira tipo e partição. Cada etapa precisa de um caminho de volta **testado**.

## 5. Remova

Só com o ok explícito do usuário, e com tudo isto resolvido:

- [ ] Nenhum uso no código, e nenhum apontado pelo time.
- [ ] O substituto, se houver, rodou um ciclo completo sem diferença inexplicada.
- [ ] Cópia do dado guardada, ou descarte combinado.

Tire junto código, testes, documentação e configuração, em um commit só disso. Apagar dado é outra ação, com outra confirmação.

**Código zumbi**, que ninguém mantém e todos usam, não pode ficar no limbo: ou ganha dono, ou ganha plano de saída.

## Entrega

O que mudou, quem foi movido, diferenças aceitas, como voltar atrás e o que falta remover.

## Desculpas comuns

| Desculpa | Realidade |
| --- | --- |
| "Ainda funciona, por que tirar?" | Sem manutenção, o custo cresce em silêncio. |
| "Alguém pode precisar" | Está no Git. Guardar por via das dúvidas custa mais. |
| "Eles migram sozinhos" | Não migram. Ajude ou faça. |
| "É só renomear a coluna" | Quem ainda lê o nome antigo quebra. Expanda e contraia. |
| "Se precisar, a gente vê como voltar" | Sem volta testada, não há volta. |
