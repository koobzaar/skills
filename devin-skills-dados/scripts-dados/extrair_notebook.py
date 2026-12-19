"""Extrai o código de um notebook para .py e aponta o que quebra ao virar script.

Uso: python extrair_notebook.py NOTEBOOK.ipynb SAIDA.py [--forcar]
Não executa nada e não copia as saídas das células, que costumam guardar dado real.
"""
import argparse
import ast
import builtins
import json
import re
import symtable
import sys
from pathlib import Path

RE_MAGIC = re.compile(r"^(\s*)((?:[\w, ]+=\s*)?[%!].*|\?\S+|\w[\w.]*\?{1,2}\s*)$")
RE_CAMINHO = re.compile(r"""["'](?:[A-Za-z]:[\\/]|s3://|/dbfs|/home/|/content/|/Users/|\\\\)""")
RE_SEGREDO = re.compile(r"""(?i)(senha|password|passwd|secret|token|api_?key|access_key)\w*["']?\s*[=:]\s*["'][^"']+["']|AKIA[0-9A-Z]{16}""")
COMPOSTOS = (ast.For, ast.AsyncFor, ast.While, ast.If, ast.With, ast.AsyncWith, ast.Try)
DO_NOTEBOOK = set(dir(builtins)) | {"display", "get_ipython", "spark", "dbutils", "__name__", "__file__", "__doc__"}


def limpar(fonte):
    """Troca comandos de notebook (%magic, !shell, nome?) por comentário, mantendo o Python válido."""
    magics, linhas = [], []
    primeira = next((l for l in fonte.splitlines() if l.strip()), "")
    if primeira.lstrip().startswith("%%") and not re.match(r"\s*%%(time|timeit|capture)\b", primeira):
        return "\n".join("# " + l for l in fonte.splitlines()), [primeira.strip().split()[0] + " (célula inteira)"]
    for l in fonte.splitlines():
        m = RE_MAGIC.match(l)
        if m:
            magics.append(l.strip().split()[0] if l.strip()[0] in "%!" else "comando de notebook")
            l = f"{m.group(1)}pass  # NOTEBOOK: {l.strip()}"
        linhas.append(l)
    return "\n".join(linhas), magics


def nomes(no):
    """(nomes lidos no nível do módulo, nomes definidos, globais lidas dentro de funções)"""
    raiz = symtable.symtable(ast.unparse(no), "celula", "exec")
    lidos, definidos, internos = set(), set(), set()
    for s in raiz.get_symbols():
        if s.is_assigned() or s.is_imported():
            definidos.add(s.get_name())
        if s.is_referenced():
            lidos.add(s.get_name())

    def descer(t, atrasado):
        for f in t.get_children():
            # Corpo de função roda depois; compreensão e lambda rodam junto com a linha.
            tarde = atrasado or (f.get_type() == "function" and f.get_name() not in ("lambda", "listcomp", "setcomp", "dictcomp", "genexpr"))
            for s in f.get_symbols():
                if s.is_global() and s.is_referenced():
                    (internos if tarde else lidos).add(s.get_name())
            descer(f, tarde)

    descer(raiz, False)
    if isinstance(no, COMPOSTOS):
        lidos -= definidos
    # A variável de uma compreensão não existe fora dela (Python 3.12+ a mostra no escopo de fora).
    locais = {n.id for c in ast.walk(no) if isinstance(c, ast.comprehension) for n in ast.walk(c.target) if isinstance(n, ast.Name)}
    return lidos - locais, definidos - locais, internos - locais


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("notebook")
    ap.add_argument("saida")
    ap.add_argument("--forcar", action="store_true")
    a = ap.parse_args()
    if Path(a.saida).exists() and not a.forcar:
        raise ValueError(f"{a.saida} já existe. Use --forcar para sobrescrever")

    nb = json.loads(Path(a.notebook).read_text(encoding="utf-8"))
    if "cells" not in nb:
        raise ValueError("formato de notebook antigo (nbformat 3) ou inválido")

    partes, celulas, avisos, estrela = [], [], [], False
    for i, c in enumerate(nb["cells"], 1):
        fonte = c.get("source", "")
        fonte = fonte if isinstance(fonte, str) else "".join(fonte)
        if not fonte.strip():
            continue
        if c["cell_type"] != "code":
            partes.append(f"# %% [texto] célula {i}\n" + "\n".join("# " + l for l in fonte.splitlines()))
            continue
        execucao = c.get("execution_count")
        codigo, magics = limpar(fonte)
        partes.append(f"# %% célula {i} [execução {execucao}]\n{codigo}")
        if magics:
            avisos.append(f"célula {i}: comandos de notebook viraram comentário: {', '.join(magics)}")
        for n, l in enumerate(fonte.splitlines(), 1):
            if RE_SEGREDO.search(l):
                avisos.append(f"célula {i}, linha {n}: PARECE CREDENCIAL no código")
            if RE_CAMINHO.search(l):
                avisos.append(f"célula {i}, linha {n}: caminho fixo")
        try:
            arvore = ast.parse(codigo)
        except SyntaxError as e:
            avisos.append(f"célula {i}: não é Python válido (linha {e.lineno}); analise à mão")
            arvore = ast.Module([], [])
        estrela |= any(isinstance(n, ast.ImportFrom) and n.names[0].name == "*" for n in ast.walk(arvore))
        celulas.append((i, execucao, [nomes(n) for n in arvore.body if not (isinstance(n, ast.ImportFrom) and n.names[0].name == "*")]))

    onde = {}
    for i, _, linhas in celulas:
        for _, definidos, _ in linhas:
            for n in definidos:
                onde.setdefault(n, i)
    vistos = set()
    for i, _, linhas in celulas:
        problemas = {}
        for lidos, definidos, internos in linhas:
            for n in lidos - vistos - DO_NOTEBOOK:
                problemas[n] = f"só é definido na célula {onde[n]}" if onde.get(n, 0) > i else (
                    "é usado antes de ser definido na própria célula" if n in onde else "não é definido em lugar nenhum")
            for n in internos - set(onde) - DO_NOTEBOOK:
                problemas[n] = "é usado dentro de função e não é definido em lugar nenhum"
            vistos |= definidos
        for n, motivo in sorted(problemas.items()):
            avisos.append(f"célula {i}: ESTADO OCULTO, `{n}` {motivo}" + (" (pode vir de um import *)" if estrela and n not in onde else ""))

    ordem = [(i, e) for i, e, _ in celulas if e is not None]
    if [e for _, e in ordem] != sorted(e for _, e in ordem):
        avisos.insert(0, "FORA DE ORDEM: as células foram executadas nesta sequência: " + ", ".join(str(i) for i, _ in sorted(ordem, key=lambda p: p[1])))
    sem = [str(i) for i, e, _ in celulas if e is None]
    if sem:
        avisos.insert(0, "células sem registro de execução: " + ", ".join(sem))

    Path(a.saida).write_text("\n\n".join(partes) + "\n", encoding="utf-8", newline="\n")
    print(f"{len(celulas)} células de código extraídas para {a.saida}")
    print("\n".join("- " + x for x in avisos) if avisos else "nenhum alerta")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
    try:
        main()
    except (ValueError, OSError) as e:
        sys.exit(f"ERRO: {e}")
