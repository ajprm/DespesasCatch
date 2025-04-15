import pandas as pd



def lerarq (caminho_csv):
    df = pd.read_csv(caminho_csv)
    df["Data"] = pd.to_datetime(df["Data"])
    return df
def total_por_categoria(df):
    return df.groupby('Categoria')['Valor'].sum().sort_values(ascending=False)

def total_geral(df):
    return df['Valor'].sum()