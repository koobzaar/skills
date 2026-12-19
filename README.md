# Skills de dados para o Devin CLI

## Instalar

No Git Bash, dentro desta pasta:

```bash
bash instalar.sh
```

Se só der para copiar texto, salve o conteúdo de `devin-skills-dados.b64.txt` em um arquivo e rode:

```bash
base64 -d -i devin-skills-dados.b64.txt > devin-skills-dados.zip
unzip devin-skills-dados.zip
cd devin-skills-dados && bash instalar.sh
```

Vale para todos os projetos. **Substitui** skills com o mesmo nome, como `spec`, `implement` e `review`. As antigas vão para `%APPDATA%\devin\backup-skills-dados`. Se você já tiver um `AGENTS.md` global, ele não é alterado: copie à mão o que quiser do arquivo desta pasta.

Precisa de Python com `pandas` e `pyarrow`.

## Você chama

O Devin também pode usar sozinho, menos a `/prep-repo`.

| Situação | Comando |
| --- | --- |
| Pedido vago ou projeto novo | `/clarify` |
| Sei o resultado, mas não o caminho | `/chase-goal` |
| Escrever o spec e o plano, com aprovação de cada um | `/spec` |
| Implementar a próxima tarefa (`/implement auto` faz todas) | `/implement` |
| Revisar o código: pronto, pronto com melhorias ou não pronto | `/review` |
| Código legado ou notebook que vira script | `/refactor-legacy` |
| Mandaram um caso que quebrou | `/debug-case` |
| Criar ou completar testes | `/data-tests` |
| Antes de entregar um arquivo ou número | `/check-numbers` |
| Trocar ou desligar algo antigo | `/migrate-retire` |
| Fechar o projeto para o GitHub | `/prep-repo` |

**Sei como fazer:** `/clarify` → `/spec` → `/implement` → `/review` → `/check-numbers`

**Não sei como fazer:** `/clarify` → `/chase-goal` → `/review` → `/check-numbers`

## O Devin usa sozinho

| Skill | Quando entra |
| --- | --- |
| `small-steps` | mudança grande ou em vários arquivos |
| `check-docs` | biblioteca, API ou versão nova |
| `clean-commits` | commit, branch ou conflito |
| `simplify-code` | código longo ou repetido |
| `safe-data` | credencial, API, SQL, dado sigiloso |
| `speed-up` | script ou query lenta |
| `pipeline-logs` | ETL, carga ou coleta |

## Agentes

| Agente | Para que serve | Modelo | Por quê |
| --- | --- | --- | --- |
| `explorer` | leitura longa de código ou dados, sem alterar nada | `gemini-4-neon-medium` | inventa pouco e lê bem contexto longo |
| `experimentador` | um experimento do `/chase-goal` | `gemini-4-carbon-high` | programa bem e inventa pouco; é mais lento e mais caro |
| `reviewer` | revisão em outro modelo, só quando você pedir | `gemini-4-neon-xhigh` | outro fornecedor, com poucos alarmes falsos |

Escolhidos com dados do [Artificial Analysis](https://artificialanalysis.ai/leaderboards/models) de 19/12/2026. Na sessão principal, o GPT-6.3 Astra em `high` fica perto do `max` em código por cerca de um terço do custo.

Confira os nomes com `devin models list`. Para trocar, edite `model:` em `%APPDATA%\devin\agents\`.

## Gasto

- O `AGENTS.md` tem uma seção "Custo" que limita revisão e subagentes. Afrouxe quando a verba aumentar.
- `/session-stats` mostra o gasto por modelo.

## Opcional

No Windows, o Devin passou a usar PowerShell por padrão. Para usar Git Bash (opção em beta), junte isto ao seu `%APPDATA%\devin\config.json`:

```json
{ "shell": { "exec_shell": "bash" } }
```

## Origem

Adaptado de [agent-skills](https://github.com/addyosmani/agent-skills), de Addy Osmani, licença MIT. Os exemplos de web viraram exemplos de dados.

| Aqui | Original |
| --- | --- |
| `clarify` | interview-me |
| `spec` | spec-driven-development, planning-and-task-breakdown |
| `implement`, `small-steps` | incremental-implementation, comando `/build` |
| `review` | code-review-and-quality |
| `data-tests` | test-driven-development |
| `debug-case` | debugging-and-error-recovery |
| `simplify-code` | code-simplification |
| `migrate-retire` | deprecation-and-migration |
| `prep-repo` | documentation-and-adrs, shipping-and-launch |
| `check-docs` | source-driven-development |
| `clean-commits` | git-workflow-and-versioning |
| `safe-data` | security-and-hardening |
| `speed-up` | performance-optimization |
| `pipeline-logs` | observability-and-instrumentation |
| `chase-goal`, `check-numbers`, `refactor-legacy` | próprias, sem original |
