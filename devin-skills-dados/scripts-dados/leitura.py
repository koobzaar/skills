"""Leitura comum de parquet, csv e excel para os scripts desta pasta."""
from pathlib import Path

import pandas as pd


def _abrir_texto(caminho):
    """Devolve (encoding, primeira linha) do primeiro encoding que lê o arquivo inteiro."""
    for enc in ("utf-8-sig", "cp1252", "latin-1"):
        try:
            with open(caminho, encoding=enc, newline="") as f:
                primeira = f.readline()
                while f.read(1 << 20):
                    pass
            return enc, primeira
        except UnicodeDecodeError:
            continue
    raise ValueError(f"não consegui decodificar {caminho}")


def ler(caminho, aba=0):
    """Lê o arquivo. CSV e Excel vêm como texto, para não esconder zero à esquerda."""
    caminho = Path(caminho)
    if not caminho.exists():
        raise FileNotFoundError(f"arquivo não encontrado: {caminho}")
    ext = caminho.suffix.lower()
    if ext in (".parquet", ".pq") or caminho.is_dir():
        return pd.read_parquet(caminho), "parquet"
    if ext in (".xlsx", ".xlsm", ".xls"):
        return pd.read_excel(caminho, sheet_name=aba, dtype=str), f"excel, aba {aba}"
    if ext in (".csv", ".txt", ".tsv"):
        enc, cabecalho = _abrir_texto(caminho)
        sep = max(";,\t|", key=cabecalho.count)
        df = pd.read_csv(caminho, sep=sep, encoding=enc, dtype=str, keep_default_na=False, na_values=[""])
        return df, f"csv, separador {sep!r}, encoding {enc}"
    raise ValueError(f"extensão não suportada: {ext or '(sem extensão)'}")
