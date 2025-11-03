import pandas as pd 
import matplotlib.pyplot as plt 
import plotly.express as px 
import streamlit as st

dados = {
 "Mês": ["Jan", "Fev", "Mar", "Abr", "Mai", "Jun", "Jul", "Ago", "Set", "Out", "Nov", "Dez"],
    "Camisa": [20, 22, 25, 18, 30, 28, 35, 40, 38, 32, 30, 34],
    "Calça": [15, 18, 20, 16, 25, 22, 27, 30, 29, 25, 20, 23],
    "Tênis": [10, 12, 14, 11, 15, 17, 19, 22, 20, 18, 16, 19]
}

df = pd.DataFrame(dados)

st.title("📊 Dashboard de Vendas - Loja de Roupas")

abas = st.tabs(["📋 Dados", "📈 Totais e Médias", "⚠️ Meses Fracos", "📉 Gráfico Matplotlib", "📊 Gráfico Empilhado", "📍 Gráfico Interativo"])

with abas[0]:
    st.subheader("Tabela de Vendas Mensais")
    st.dataframe(df)

with abas[1]:
    total_vendas = df[["Camisa", "Calça", "Tênis"]].sum()
    media_vendas = df[["Camisa", "Calça", "Tênis"]].mean()

    st.subheader("Total anual por produto")
    st.write(total_vendas)

    st.subheader("Média mensal por produto")
    st.write(media_vendas)

with abas[2]:
    meses_fracos = df[(df["Camisa"] <20) | (df["Calça"] <20) | (df["Tênis"] < 20)]
    st.subheader("Meses com Vendas Baixas")
    st.dataframe(meses_fracos)

with abas[3]:
    st.subheader("Evolução das Vendas Mensais")
    fig, ax = plt.subplots(figsize=(10,6))
    ax.plot(df["Mês"], df["Camisa"], marker='o', label="Camisa")
    ax.plot(df["Mês"], df["Calça"], marker='s', label="Calça")
    ax.plot(df["Mês"], df["Tênis"], marker='^', label="Tênis")
    ax.set_title("Evolução das Vendas Mensais")
    ax.set_xlabel("Mês")
    ax.set_ylabel("Quantidade Vendida")
    ax.legend()
    ax.grid(True)
    st.pyplot(fig)

with abas[4]:
    st.subheader("Vendas Mensais Empilhadas")
    fig2, ax2 = plt.subplots(figsize=(10,6))
    df.plot(
        x="Mês",
        y=["Camisa", "Calça", "Tênis"],
        kind="bar",
        stacked=True,
        color=["skyblue", "lightgreen", "salmon"],
        ax=ax2
    )
    ax2.set_title("Vendas Mensais Empilhadas por Produto")
    ax2.set_xlabel("Mês")
    ax2.set_ylabel("Quantidade Vendida")
    st.pyplot(fig2)

with abas[5]:
    st.subheader("Evolução Interativa (Plotly)")
    fig3 = px.line(
        df,
        x="Mês",
        y=["Camisa", "Calça", "Tênis"],
        title="Evolução Interativa das Vendas Mensais",
        labels={"value":"Quantidade Vendida", "variable":"Produto"},
        markers=True
)
st.plotly_chart(fig3)
