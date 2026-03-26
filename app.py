import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(layout="wide")


#Título
st.title("Dashboard - Qualidade do Vinho")

# Carregar dados
df = pd.read_csv(
    "https://archive.ics.uci.edu/ml/machine-learning-databases/wine-quality/winequality-red.csv",
    sep=";"
)

#Sidebar
st.sidebar.title("Filtros")

#Filtro de qualidade
qualidade = st.sidebar.slider(
    "Qualidade mínima",
    int(df.quality.min()),
    int(df.quality.max()),
    5
)

#Seleção de variável
coluna = st.sidebar.selectbox("Escolha uma variável", df.columns)

#Aplicar filtro
df_filtrado = df[df["quality"] >= qualidade]

#Mostrar dados
if st.sidebar.checkbox("Mostrar dados"):
    st.write(df_filtrado.head())

col1, col2 = st.columns(2)

with col1:
    st.subheader("Distribuição")
    fig1 = px.histogram(df_filtrado, x=coluna, height=400)
    st.plotly_chart(fig1, use_container_width=True)

with col2:
    st.subheader("Álcool vs Qualidade")
    fig2 = px.scatter(
        df_filtrado,
        x="alcohol",
        y="quality",
        color="quality",
        height=400
    )
    st.plotly_chart(fig2, use_container_width=True)


st.subheader("Correlação entre Variáveis")

fig3 = px.imshow(
    df_filtrado.corr(),
    text_auto=True,
    aspect="auto",
    height=600
)

st.plotly_chart(fig3, use_container_width=True)
