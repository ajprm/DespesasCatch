"""Funções de leitura e análise das despesas, usadas pelo dashboard."""

import pandas as pd


def lerarq(caminho_csv):
    """Lê o CSV de despesas e converte a coluna Data para datetime."""
    df = pd.read_csv(caminho_csv)
    df["Data"] = pd.to_datetime(df["Data"])
    return df


def filtrar(df, departamentos, categorias, data_inicio, data_fim):
    """Aplica os filtros de departamento, categoria e período."""
    return df[
        df["Departamento"].isin(departamentos)
        & df["Categoria"].isin(categorias)
        & (df["Data"] >= pd.to_datetime(data_inicio))
        & (df["Data"] <= pd.to_datetime(data_fim))
    ]


def total_geral(df):
    return df["Valor"].sum()


def ticket_medio(df):
    return df["Valor"].mean() if len(df) else 0.0


def total_por_categoria(df):
    return df.groupby("Categoria")["Valor"].sum().sort_values(ascending=False)


def total_por_departamento(df):
    return df.groupby("Departamento")["Valor"].sum().sort_values(ascending=False)


def total_por_mes(df):
    mensal = df.groupby(df["Data"].dt.to_period("M"))["Valor"].sum()
    mensal.index = mensal.index.to_timestamp()
    return mensal


def maiores_despesas(df, n=5):
    return df.nlargest(n, "Valor")
