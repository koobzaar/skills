---
name: prep-repo
description: Deixa o repositório pronto para publicar, com checagem de segredos, execução do zero, README e registro das decisões. Chame ao fechar um projeto ou antes de mandar para o GitHub.
argument-hint: "[caminho do repositório]"
triggers:
  - user
---

# Preparar o repositório

Documente decisões, não só código. O código mostra o que foi feito; a documentação explica **por que** e o que foi descartado.

Sem ok explícito, não faça push, não reescreva histórico e não apague nada.

## 1. Segredos e dados

```bash
bash "$APPDATA/devin/scripts-dados/checar_repo.sh"
```

O script procura nos arquivos atuais e no histórico e mostra só nomes. Ele busca por padrão de texto e deixa passar coisas; diga isso na entrega.

- **Credencial:** avise na hora. Precisa ser trocada; apagar o arquivo não a tira do histórico.
- **Dado real no histórico:** explique as opções (repositório novo ou reescrita) e deixe o usuário decidir.

## 2. Qualidade

- [ ] Testes passam e a última mudança foi revisada.
- [ ] Sem `print` de depuração, código comentado, cópia `_v2_final` ou TODO que já devia estar feito.
- [ ] Falhas esperadas têm tratamento e mensagem clara.
- [ ] Caminho da sua máquina virou parâmetro.
- [ ] `.gitignore` cobre dados, saídas, `.baseline/`, `.explore/`, `.env`, ambiente virtual e caches.

Antes de remover algo, confirme que ninguém usa.

## 3. Do zero

Crie um ambiente virtual novo fora do repositório, instale as dependências declaradas, rode e teste. Fixe as versões que funcionaram.

## 4. README

1. O que faz e para quem, em um parágrafo.
2. Como instalar e rodar, com comandos que você executou.
3. Tabela de comandos.
4. Entradas e saídas: origem, formato, chave, o que é uma linha.
5. Estrutura do projeto e regras que não são óbvias.
6. Problemas conhecidos.

Frases concretas, sem propaganda. Não afirme o que não conferiu. Nome de cliente, servidor interno e número sigiloso ficam de fora.

## 5. Decisões

Registre a escolha que seria cara de reverter: formato, fonte, biblioteca, regra de cálculo. Siga o padrão do projeto. Se não houver, use `docs/decisions/001-titulo.md`:

```markdown
# 001: <decisão>
Situação: aceita | substituída por 00X
Data:
Contexto: <o problema e os limites>
Decisão:
Alternativas: <opção: por que não>
Consequências: <o que fica mais fácil e mais difícil>
```

Não apague decisão antiga. Escreva outra que a substitui.

No código, comente o **porquê** e as armadilhas, não o que a linha já diz.

## 6. Volta

Deixe escrito como voltar à versão anterior: commit, arquivo ou tabela, e quem avisar.

## Entrega

```text
Veredito: PRONTO | PRONTO COM MELHORIAS | NÃO PRONTO
Bloqueantes: <credencial, dado real, não roda do zero>
Mudanças leves:
Precisa da sua decisão:
```

## Desculpas comuns

| Desculpa | Realidade |
| --- | --- |
| "O código se explica" | Mostra o quê, não o porquê nem o que foi descartado. |
| "Ninguém lê documentação" | Agentes leem. Você, daqui a três meses, também. |
| "Documento quando estabilizar" | Até lá, metade dos motivos foi esquecida. |
