"""Compara duas saídas (antiga e nova) e resume as diferenças, sem mostrar valores.

Uso: python comparar_saidas.py ANTIGA NOVA [--chave col1,col2] [--tolerancia 1e-9] [--ignorar col] [--mostrar N]
Código de saída: 0 iguais, 1 diferentes, 2 erro.
Sem --chave, compara as linhas como conjunto com repetição, sem tolerância numérica.
A ordem das linhas e das colunas não conta. Prefira comparar arquivos do mesmo formato.
--mostrar N imprime até N exemplos por coluna. Só use se o dado puder ser lido pelo modelo.
"""
import argparse
import sys
import warnings
from functools import reduce

import numpy as np
import pandas as pd

from leitura import ler

RE_NUMERO = r"[+-]?(?:0|[1-9]\d*)(?:\.\d+)?(?:[eE][+-]?\d+)?"


def texto(s):
    """Texto de cada valor, com marca própria para nulo (pandas 2 e 3 convertem nulo de formas diferentes)."""
    return s.astype(str).astype(object).where(s.notna(), "<NULO>")


def juntar(df, cols):
    """Uma chave de texto por linha, a partir de várias colunas."""
    return reduce(lambda x, y: x + "\x1f" + y, (texto(df[c]) for c in cols))


def como_numero(s):
    """Série numérica, ou nulo onde o valor não é número. '007' não é número: zero à esquerda importa."""
    if pd.api.types.is_bool_dtype(s):
        return pd.Series(np.nan, index=s.index)
    if pd.api.types.is_numeric_dtype(s):
        return s.astype("Float64").astype(float)
    t = s.astype(str)
    return pd.to_numeric(t.where(t.str.fullmatch(RE_NUMERO)), errors="coerce").astype(float)


def diferentes(a, b, tol):
    """Máscara das posições em que a e b diferem. Nulo é igual a nulo."""
    na, nb = a.isna().to_numpy(), b.isna().to_numpy()
    iguais = (texto(a).to_numpy() == texto(b).to_numpy()) & ~na & ~nb
    x, y = como_numero(a).to_numpy(), como_numero(b).to_numpy()
    # Tolerância relativa ao maior valor; abaixo de 1 ela vale como absoluta.
    perto = np.isfinite(x) & np.isfinite(y) & (np.abs(x - y) <= tol * np.maximum(1, np.maximum(np.abs(x), np.abs(y))))
    return ~(iguais | perto | (na & nb))


def colunas(txt, df, nome):
    cols = [c.strip() for c in txt.split(",") if c.strip()]
    faltam = [c for c in cols if c not in df.columns]
    if faltam:
        raise ValueError(f"coluna(s) {faltam} não existe(m) em {nome}")
    return cols


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("antiga")
    ap.add_argument("nova")
    ap.add_argument("--chave", default="")
    ap.add_argument("--tolerancia", type=float, default=1e-9)
    ap.add_argument("--ignorar", default="")
    ap.add_argument("--mostrar", type=int, default=0)
    a = ap.parse_args()

    antiga, _ = ler(a.antiga)
    nova, _ = ler(a.nova)
    for df, nome in ((antiga, "antiga"), (nova, "nova")):
        if not df.columns.is_unique:
            raise ValueError(f"a saída {nome} tem nome de coluna repetido")
    ignorar = [c.strip() for c in a.ignorar.split(",") if c.strip()]
    antiga = antiga.drop(columns=[c for c in ignorar if c in antiga])
    nova = nova.drop(columns=[c for c in ignorar if c in nova])
    chave = colunas(a.chave, antiga, "antiga")
    colunas(a.chave, nova, "nova")

    problemas = []
    print(f"linhas: {len(antiga)} -> {len(nova)}")
    if len(antiga) != len(nova):
        problemas.append("número de linhas")
    so_antiga = [c for c in antiga if c not in nova]
    so_nova = [c for c in nova if c not in antiga]
    if so_antiga or so_nova:
        problemas.append("colunas")
        print(f"colunas só na antiga: {so_antiga}\ncolunas só na nova: {so_nova}")
    comuns = [c for c in antiga if c in nova]
    if not comuns:
        raise ValueError("nenhuma coluna em comum")
    tipos = [f"{c}: {antiga[c].dtype} -> {nova[c].dtype}" for c in comuns if antiga[c].dtype != nova[c].dtype]
    if tipos:
        problemas.append("tipos")
        print("tipos diferentes: " + "; ".join(tipos))

    if chave:
        for df, nome in ((antiga, "antiga"), (nova, "nova")):
            rep = df.duplicated(chave, keep=False).sum()
            if rep:
                raise ValueError(f"a chave {chave} repete em {rep} linhas da saída {nome}. Use uma chave única ou rode sem --chave")
        ia, ib = (df.set_index(juntar(df, chave)) for df in (antiga, nova))
        perdidas, novas = ia.index.difference(ib.index), ib.index.difference(ia.index)
        print(f"chaves só na antiga: {len(perdidas)} | só na nova: {len(novas)}")
        if len(perdidas) or len(novas):
            problemas.append("chaves")
        juntas = ia.index.intersection(ib.index)
        ia, ib = ia.loc[juntas], ib.loc[juntas]
        print(f"chaves em comum: {len(juntas)}")
        for c in comuns:
            if c in chave:
                continue
            m = diferentes(ia[c], ib[c], a.tolerancia)
            if m.any():
                problemas.append(f"valores de {c}")
                x, y = como_numero(ia[c])[m], como_numero(ib[c])[m]
                ambos = x.notna().to_numpy() & y.notna().to_numpy()
                extra = f", maior diferença {np.abs(x.to_numpy() - y.to_numpy())[ambos].max():.6g}" if ambos.any() else ""
                print(f"  {c}: {m.sum()} valores diferentes{extra}")
                for k in ia.index[m][: a.mostrar]:
                    print(f"    {k.split(chr(31))}: {ia.at[k, c]!r} -> {ib.at[k, c]!r}")
    else:
        ca, cb = (juntar(df, comuns).value_counts() for df in (antiga, nova))
        dif = ca.subtract(cb, fill_value=0)
        falta, sobra = int(dif[dif > 0].sum()), int(-dif[dif < 0].sum())
        print(f"linhas só na antiga: {falta} | só na nova: {sobra} (use --chave para saber em que coluna)")
        if falta or sobra:
            problemas.append("conteúdo das linhas")

    for c in comuns:
        x, y = como_numero(antiga[c]), como_numero(nova[c])
        if c not in chave and x.notna().any() and y.notna().any():
            sx, sy = x.sum(), y.sum()
            if not np.isclose(sx, sy, rtol=max(a.tolerancia, 1e-12), atol=a.tolerancia):
                print(f"  soma de {c} mudou {sy - sx:+.6g}" + (f" ({100 * (sy - sx) / abs(sx):+.4f}%)" if sx else ""))

    print("RESULTADO: " + ("DIFERENTES em " + ", ".join(problemas) if problemas else "IGUAIS"))
    return 1 if problemas else 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
    warnings.filterwarnings("ignore")
    try:
        sys.exit(main())
    except (ValueError, OSError, ImportError) as e:
        print(f"ERRO: {e}", file=sys.stderr)
        sys.exit(2)
