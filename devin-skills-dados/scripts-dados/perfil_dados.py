"""Perfil de um arquivo de dados, sem mostrar valores (seguro para dado sigiloso).

Uso: python perfil_dados.py ARQUIVO [--chave col1,col2] [--aba NOME] [--valores]
--valores acrescenta mínimo, máximo e os valores mais comuns. Só use se o dado puder ser lido pelo modelo.
"""
import argparse
import sys
import warnings

import pandas as pd

from leitura import ler

RE_NUM_PONTO = r"[+-]?\d+(?:\.\d+)?"
RE_NUM_BR = r"[+-]?(?:\d{1,3}(?:\.\d{3})+|\d+),\d+"
RE_ISO = r"\d{4}-\d{2}-\d{2}(?:[T ].*)?"
RE_BR = r"\d{1,2}/\d{1,2}/\d{4}(?: .*)?"


def alertas_texto(s):
    t = s.astype(str)
    cont = {
        "vazio ou só espaço": t.str.strip().eq("").sum(),
        "espaço nas pontas": (t.ne(t.str.strip()) & t.str.strip().ne("")).sum(),
        "nulo escrito como texto": t.str.strip().str.lower().isin(["nan", "null", "none", "n/a", "na", "-"]).sum(),
        "zero à esquerda": t.str.fullmatch(r"0\d+").sum(),
    }
    n = len(t)
    formatos = {
        "número com ponto": t.str.fullmatch(RE_NUM_PONTO).sum(),
        "número com vírgula": t.str.fullmatch(RE_NUM_BR).sum(),
        "data aaaa-mm-dd": t.str.fullmatch(RE_ISO).sum(),
        "data dd/mm/aaaa": t.str.fullmatch(RE_BR).sum(),
    }
    saida = [f"{k}: {v}" for k, v in cont.items() if v]
    achados = {k: int(v) for k, v in formatos.items() if v}
    resto = n - sum(achados.values())
    if achados:
        saida += [f"{k}: {v}" for k, v in achados.items()]
        if len(achados) > 1 or resto:
            saida.append(f"FORMATO MISTO (outros: {resto})")
    caixa = t.str.strip().str.lower().nunique()
    if caixa < t.nunique():
        saida.append(f"{t.nunique() - caixa} valor(es) diferem só por maiúscula ou espaço")
    return saida


def alertas(s):
    if pd.api.types.is_bool_dtype(s):
        return []
    if pd.api.types.is_numeric_dtype(s):
        cont = {"negativos": (s < 0).sum(), "zeros": (s == 0).sum(), "infinitos": s.isin([float("inf"), float("-inf")]).sum()}
        saida = [f"{k}: {v}" for k, v in cont.items() if v]
        if pd.api.types.is_float_dtype(s) and len(s) and (s % 1 == 0).all():
            saida.append("float só com inteiros (nulo mudou o tipo?)")
        return saida
    if pd.api.types.is_datetime64_any_dtype(s):
        agora = pd.Timestamp.now(tz=s.dt.tz)
        cont = {"datas futuras": (s > agora).sum(), "antes de 1900": (s.dt.year < 1900).sum()}
        return [f"{k}: {v}" for k, v in cont.items() if v]
    tipos = s.map(lambda v: type(v).__name__).value_counts()
    saida = []
    if len(tipos) > 1:
        saida.append("TIPOS MISTOS " + ", ".join(f"{t}={n}" for t, n in tipos.items()))
    textos = s[s.map(lambda v: isinstance(v, str))]
    return saida + (alertas_texto(textos) if len(textos) else [])


def distintos(s):
    try:
        return s.nunique()
    except TypeError:  # listas e dicionários dentro da coluna
        return s.astype(str).nunique()


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("arquivo")
    ap.add_argument("--chave", default="")
    ap.add_argument("--aba", default=0)
    ap.add_argument("--valores", action="store_true")
    a = ap.parse_args()

    df, origem = ler(a.arquivo, a.aba)
    print(f"{a.arquivo} ({origem})\nlinhas: {len(df)} | colunas: {df.shape[1]} | linhas idênticas repetidas: {df.astype(str).duplicated().sum()}")

    chave = [c.strip() for c in a.chave.split(",") if c.strip()]
    if chave:
        faltam = [c for c in chave if c not in df.columns]
        if faltam:
            raise ValueError(f"chave inexistente: {faltam}. Colunas: {list(df.columns)}")
        print(f"chave {chave}: linhas com chave repetida: {df.duplicated(chave, keep=False).sum()} | com nulo na chave: {df[chave].isna().any(axis=1).sum()}")

    print("\ncoluna | tipo | nulos | distintos | alertas")
    for i, col in enumerate(df.columns):
        s = df.iloc[:, i]
        v = s.dropna()
        notas = alertas(v)
        if len(v) == 0:
            notas = ["TODA NULA"]
        elif distintos(v) == 1:
            notas.append("valor único")
        pct = 100 * s.isna().mean() if len(s) else 0
        print(f"{col} | {s.dtype} | {s.isna().sum()} ({pct:.1f}%) | {distintos(v)} | {'; '.join(notas) or '-'}")
        if a.valores and len(v):
            try:
                print(f"    mín: {v.min()} | máx: {v.max()}")
            except TypeError:
                pass
            print(f"    mais comuns: {v.astype(str).value_counts().head(5).to_dict()}")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
    warnings.filterwarnings("ignore")
    try:
        main()
    except (ValueError, OSError, ImportError) as e:
        sys.exit(f"ERRO: {e}")
