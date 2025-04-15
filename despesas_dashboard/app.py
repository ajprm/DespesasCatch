import streamlit as st
import pandas as pd

# ===== CONFIGURAÇÃO DA PÁGINA =====
st.set_page_config(page_title="Dashboard de Despesas", layout="wide")
st.title("📊 Dashboard de Despesas da Empresa")


try:
    df = pd.read_csv('exemplo_despesas.csv') #arquivo já em despesas_dashboard
    df['Data'] = pd.to_datetime(df['Data'])

    # filtros
    st.sidebar.header("🔍 Filtros")

    departamentos = st.sidebar.multiselect(
        "Departamento", options=df['Departamento'].unique(), default=df['Departamento'].unique()
    )

    categorias = st.sidebar.multiselect(
        "Categoria", options=df['Categoria'].unique(), default=df['Categoria'].unique()
    )

    # Filtrar Data
    data_min = df['Data'].min()
    data_max = df['Data'].max()
    data_inicio, data_fim = st.sidebar.date_input(
        "Período", [data_min, data_max], min_value=data_min, max_value=data_max
    )

    #Aplicar filtros =====
    df_filtrado = df[
        (df['Departamento'].isin(departamentos)) &
        (df['Categoria'].isin(categorias)) &
        (df['Data'] >= pd.to_datetime(data_inicio)) &
        (df['Data'] <= pd.to_datetime(data_fim))
    ]

    # Exibir tabela
    st.subheader("📄 Tabela de Despesas Filtrada")
    st.dataframe(df_filtrado, use_container_width=True)

    # total filtrado
    total = df_filtrado['Valor'].sum()
    st.success(f"💰 Total de Despesas no Período: R$ {total:.2f}")

except FileNotFoundError:
    st.error(" Arquivo CSV não encontrado. Verifique o caminho.")
except Exception as e:
    st.error(f" Erro ao carregar os dados: {e}")
