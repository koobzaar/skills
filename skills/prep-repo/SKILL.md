---
name: prep-repo
description: Deixa o repositório limpo, documentado e sem dado sigiloso ou credencial, pronto para o GitHub. Chame ao fechar um projeto ou antes de publicar.
argument-hint: "[caminho do repositório]"
triggers:
  - user
---

# Preparar o repositório

Hoje o destino é um git bare local, depois será o GitHub. O que entra no histórico vai junto na mudança, então a checagem de dado e credencial vem primeiro.

Não faça push, não reescreva histórico e não apague nada sem ok explícito.

## 1. Dados e credenciais

Rode na raiz do repositório:

```bash
bash "$APPDATA/devin/scripts-dados/checar_repo.sh"
```

O script procura arquivo de dados, possível credencial e notebook com saída salva, nos arquivos atuais e no histórico. Mostra só nomes de arquivo e commits, nunca o conteúdo. A busca é por padrão de texto e deixa passar coisas; diga isso na entrega.

- **Credencial encontrada:** avise na hora. Ela precisa ser trocada, porque apagar o arquivo não a tira do histórico.
- **Dado real no histórico:** explique as opções (repositório novo sem histórico ou reescrita) e deixe o usuário escolher.

## 2. Limpeza

- `.gitignore` cobrindo dados, saídas, `.baseline/`, `.explore/`, `.env`, `__pycache__/`, ambiente virtual e `.ipynb_checkpoints/`.
- Remova arquivo temporário, cópia `_v2_final` e código comentado, depois de confirmar que nada usa.
- Caminho fixo da sua máquina vira parâmetro.

## 3. Rodar do zero

Crie um ambiente virtual novo fora do repositório, instale pelas dependências declaradas e rode os testes. É o que pega biblioteca esquecida. Fixe as versões que você testou.

## 4. README

Uma página basta, escrita para quem nunca viu o projeto:

1. O que faz e para quem, em duas frases.
2. Como instalar e rodar, com comandos que você executou.
3. Entradas e saídas: origem, formato, chave e o que cada linha representa.
4. Regras de negócio que não são óbvias no código.
5. Como testar e problemas conhecidos.

Nada de seção vazia, selo ou texto promocional. Nome de cliente, servidor interno e número sigiloso ficam de fora.

## 5. Decisões

Se houve escolha cara de reverter, como formato, fonte ou regra de cálculo, registre em `docs/decisoes.md`: data, decisão, motivo e o que foi descartado, em até 5 linhas cada. Se não houve, não crie o arquivo.

## 6. Commits

Separe limpeza, documentação e código. Mensagem no padrão que o repositório já usa, dizendo o motivo da mudança. Confira `git status` e `git diff --staged --stat` antes de cada commit.

## Entrega

```text
Veredito: PRONTO | NÃO PRONTO
Bloqueios: <credencial, dado real, não roda do zero>
Feito:
Precisa da sua decisão:
```
