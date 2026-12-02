# 📊 Expense Dashboard (Streamlit)

Interactive dashboard to explore a company's expenses by **department, category and period**, with KPIs, charts and CSV export. Built with **Streamlit, Pandas and Plotly**.

<p align="center">
  <img src="images/dashboard.png" width="90%"/>
</p>

---

## ✨ Features

- **KPI cards**: total spent, number of expenses, average ticket and top category
- **Charts**: spending by category, share by department and monthly trend
- **Filters** in the sidebar: department, category and date range, applied to every view
- **Top 5 largest expenses** and the full filtered table
- **Upload your own CSV** or use the bundled sample data
- **Download** the filtered data as CSV
- Values formatted in Brazilian currency (R$)

## 🧱 How it's organized

The analysis logic lives in `analise.py` (reading, filtering and aggregations), separate from the interface in `app.py`. This keeps the calculations easy to test and reuse outside Streamlit.

```
despesas_dashboard/
├── app.py                  # Streamlit interface: filters, KPIs, charts, tables
├── analise.py              # Data loading, filtering and aggregations (Pandas)
├── exemplo_despesas.csv    # Sample data: 6 months of fictional expenses
└── requirements.txt
```

## 📄 CSV format

| Column | Example |
|---|---|
| `Data` | `2025-01-03` |
| `Categoria` | `Transporte` |
| `Departamento` | `Vendas` |
| `Descrição` | `Viagem para reunião com cliente` |
| `Valor` | `420.00` |

## 🚀 Run locally

```bash
git clone https://github.com/ajprm/DespesasCatch.git
cd DespesasCatch/despesas_dashboard
pip install -r requirements.txt
streamlit run app.py
```

Then open `http://localhost:8501`.

## 🧰 Stack

Python · Streamlit · Pandas · Plotly

---

*The sample dataset is fictional and was generated for demonstration purposes.*
