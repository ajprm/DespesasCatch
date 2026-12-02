from pathlib import Path

import plotly.express as px
import streamlit as st

import analise

# ===== CONFIGURAÇÃO DA PÁGINA =====
st.set_page_config(page_title="Dashboard de Despesas", page_icon="📊", layout="wide")
st.title("📊 Dashboard de Despesas da Empresa")

CSV_PADRAO = Path(__file__).parent / "exemplo_despesas.csv"


def brl(valor):
    """Formata um número no padrão de moeda brasileiro."""
    return f"R$ {valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


@st.cache_data
def carregar(arquivo):
    return analise.lerarq(arquivo)


# ===== DADOS =====
st.sidebar.header("📁 Dados")
upload = st.sidebar.file_uploader(
    "Envie seu CSV (Data, Categoria, Departamento, Descrição, Valor)", type="csv"
)

try:
    df = carregar(upload if upload is not None else CSV_PADRAO)
except Exception as e:
    st.error(f"Erro ao carregar os dados: {e}")
    st.stop()

# ===== FILTROS =====
st.sidebar.header("🔍 Filtros")
departamentos = st.sidebar.multiselect(
    "Departamento", options=sorted(df["Departamento"].unique()), default=sorted(df["Departamento"].unique())
)
categorias = st.sidebar.multiselect(
    "Categoria", options=sorted(df["Categoria"].unique()), default=sorted(df["Categoria"].unique())
)
data_min, data_max = df["Data"].min().date(), df["Data"].max().date()
periodo = st.sidebar.date_input("Período", [data_min, data_max], min_value=data_min, max_value=data_max)

if len(periodo) != 2:
    st.info("Selecione a data inicial e a final do período.")
    st.stop()

df_filtrado = analise.filtrar(df, departamentos, categorias, *periodo)

if df_filtrado.empty:
    st.warning("Nenhuma despesa encontrada com esses filtros.")
    st.stop()

# ===== KPIs =====
por_categoria = analise.total_por_categoria(df_filtrado)
c1, c2, c3, c4 = st.columns(4)
c1.metric("💰 Total gasto", brl(analise.total_geral(df_filtrado)))
c2.metric("🧾 Nº de despesas", len(df_filtrado))
c3.metric("📐 Ticket médio", brl(analise.ticket_medio(df_filtrado)))
c4.metric("🏷️ Maior categoria", por_categoria.index[0])
c4.caption(brl(por_categoria.iloc[0]))

st.divider()

# ===== GRÁFICOS =====
col_a, col_b = st.columns(2)

with col_a:
    st.subheader("Gastos por categoria")
    fig_cat = px.bar(
        por_categoria.sort_values(), orientation="h",
        labels={"value": "Valor (R$)", "Categoria": ""}, text_auto=".2s",
    )
    fig_cat.update_layout(showlegend=False, margin=dict(l=0, r=0, t=10, b=0))
    st.plotly_chart(fig_cat, width="stretch")

with col_b:
    st.subheader("Gastos por departamento")
    por_dep = analise.total_por_departamento(df_filtrado).reset_index()
    fig_dep = px.pie(por_dep, names="Departamento", values="Valor", hole=0.5)
    fig_dep.update_layout(margin=dict(l=0, r=0, t=10, b=0))
    st.plotly_chart(fig_dep, width="stretch")

st.subheader("Evolução mensal")
mensal = analise.total_por_mes(df_filtrado).reset_index()
mensal.columns = ["Mês", "Valor"]
fig_mes = px.line(mensal, x="Mês", y="Valor", markers=True, labels={"Valor": "Valor (R$)"})
fig_mes.update_layout(margin=dict(l=0, r=0, t=10, b=0), yaxis_rangemode="tozero")  # eixo começa no zero
st.plotly_chart(fig_mes, width="stretch")

# ===== TABELAS =====
col_c, col_d = st.columns([1, 2])

with col_c:
    st.subheader("🔝 Maiores despesas")
    top = analise.maiores_despesas(df_filtrado)[["Data", "Descrição", "Valor"]].copy()
    top["Data"] = top["Data"].dt.strftime("%d/%m/%Y")
    top["Valor"] = top["Valor"].map(brl)
    st.dataframe(top, hide_index=True, width="stretch")

with col_d:
    st.subheader("📄 Despesas filtradas")
    st.dataframe(
        df_filtrado.sort_values("Data", ascending=False),
        hide_index=True, width="stretch",
        column_config={
            "Data": st.column_config.DateColumn(format="DD/MM/YYYY"),
            "Valor": st.column_config.NumberColumn(format="R$ %.2f"),
        },
    )
    st.download_button(
        "⬇️ Baixar dados filtrados (CSV)",
        df_filtrado.to_csv(index=False).encode("utf-8"),
        file_name="despesas_filtradas.csv",
        mime="text/csv",
    )
