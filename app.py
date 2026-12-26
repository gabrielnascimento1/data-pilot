import plotly.express as px
import streamlit as st

from src import agent, metrics

st.set_page_config(page_title="Data Pilot", layout="wide")
st.title("Data Pilot — Vendas")

try:
    df = metrics.carregar_dados("data/vendas_clean.csv")
except FileNotFoundError:
    st.error("Arquivo data/vendas_clean.csv não encontrado. Rode `python src/prep.py` no terminal.")
    st.stop()

menu = st.sidebar.radio("Menu", ["Painel", "Conversa"])

if menu == "Painel":
    tipos = ["Todos"] + sorted(df["tipo"].dropna().unique().tolist())
    tipo_escolhido = st.sidebar.selectbox("Filtrar por categoria (Tipo)", tipos)

    df_filtrado = df if tipo_escolhido == "Todos" else df[df["tipo"] == tipo_escolhido]

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Receita Total", f"R$ {metrics.receita_total(df_filtrado):,.2f}")
    c2.metric("Pedidos", metrics.total_pedidos(df_filtrado))
    c3.metric("Ticket Médio", f"R$ {metrics.ticket_medio(df_filtrado):,.2f}")
    c4.metric("Lucro Total", f"R$ {metrics.lucro_total(df_filtrado):,.2f}")

    st.caption(f"Margem de lucro: {metrics.margem_lucro(df_filtrado):.2f}%")

    df_mes = metrics.receita_por_mes(df_filtrado)
    fig = px.bar(df_mes, x="mes", y="faturamento", title="Receita por Mês")
    st.plotly_chart(fig, use_container_width=True)

else:
    if "historico" not in st.session_state:
        st.session_state.historico = []

    for item in st.session_state.historico:
        with st.chat_message(item["role"]):
            st.markdown(item["content"])

    pergunta = st.chat_input("Pergunte sobre receita, pedidos, ticket médio ou lucro...")
    if pergunta:
        st.session_state.historico.append({"role": "user", "content": pergunta})
        with st.chat_message("user"):
            st.markdown(pergunta)

        with st.chat_message("assistant"):
            with st.spinner("Consultando métricas..."):
                try:
                    resposta = agent.responder_pergunta(pergunta, df)
                except Exception as exc:
                    resposta = f"Falha ao consultar o modelo gratuito no OpenRouter: {exc}"
            st.markdown(resposta)
            st.session_state.historico.append({"role": "assistant", "content": resposta})