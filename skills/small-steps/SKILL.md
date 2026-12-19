---
name: small-steps
description: Entrega a mudança em fatias finas que funcionam e podem ser conferidas. Use ao alterar mais de um arquivo, pegar a próxima tarefa de um plano ou quando estiver prestes a escrever muito código de uma vez.
triggers:
  - model
---

# Passos pequenos

Implemente um pedaço, teste, confira e só então avance. Cada passo deixa o projeto funcionando.

**Não use** em mudança de uma função em um arquivo.

```text
implementar → testar → conferir → commit → próxima fatia
```

O commit segue `clean-commits`: só quando o usuário ou a skill em uso autorizou.

## Como fatiar

- **Vertical, o padrão:** um caminho completo por vez. Primeiro ler, transformar e gravar um mês com a regra principal; depois as outras regras; depois os outros meses.
- **Risco primeiro:** comece pelo mais incerto. Se falhar, você descobre antes de investir no resto.
- **Contrato primeiro:** se duas partes andam separadas, combine antes as colunas, os tipos e a chave.

## Regras

1. **Simplicidade.** Qual é a coisa mais simples que funciona? Três linhas parecidas são melhores que uma abstração cedo demais. Faça a versão óbvia e correta; otimize depois.
2. **Escopo.** Toque só no que a tarefa pede. Não limpe o código ao lado, não remova comentário que não entende, não acrescente o que "parece útil". Anote:

   ```text
   NOTEI, MAS NÃO MEXI:
   - vendas.py tem um import sem uso (fora desta tarefa)
   ```

3. **Uma coisa por vez.** Não misture regra nova, refatoração e configuração.
4. **Sempre rodando.** Nada fica quebrado entre um passo e outro.
5. **Padrão seguro.** Comportamento novo começa desligado ou conservador. Na dúvida, não grava por cima.
6. **Fácil de desfazer.** Não apague e substitua no mesmo commit.

Depois que um comando passou, não rode de novo sem ter mudado nada.

## Desculpas comuns

| Desculpa | Realidade |
| --- | --- |
| "Testo tudo no final" | Erro no passo 1 estraga do 2 ao 5. |
| "É mais rápido fazer de uma vez" | Até quebrar e ninguém saber qual das 500 linhas foi. |
| "Essa refatoração é pequena, vai junto" | Misturada, dificulta revisar e desfazer. |

## Sinais de alerta

- Mais de 100 linhas escritas sem rodar nada.
- "Já que estou aqui, aproveito e..."
- Abstração antes do terceiro uso.
- Muita mudança acumulada sem commit.
