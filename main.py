import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Configuração da página
st.set_page_config(
    page_title="Dashboard de Notas de Corte",
    page_icon="📊",
    layout="wide"
)

# Título
st.title("📊 Dashboard de Análise de Notas de Corte")
st.markdown("Exemplo com dados simulados dos processos seletivos.")

# Dados simulados
dados = {
    "Ano": [2019, 2020, 2021, 2022, 2023, 2024, 2025],

    "Inf_Media": [68, 70, 72, 74, 73, 75, 77],
    "Inf_Corte": [75, 76, 78, 80, 79, 81, 83],

    "Agr_Media": [60, 62, 63, 65, 66, 67, 68],
    "Agr_Corte": [68, 69, 71, 72, 73, 74, 75],

    "Adm_Media": [64, 65, 67, 68, 69, 70, 71],
    "Adm_Corte": [72, 73, 74, 76, 75, 77, 78]
}

df = pd.DataFrame(dados)

# Métricas principais
col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "Maior Nota de Corte",
        f"{df['Inf_Corte'].max():.0f}"
    )

with col2:
    st.metric(
        "Média Geral Informática",
        f"{df['Inf_Media'].mean():.1f}"
    )

with col3:
    st.metric(
        "Ano Mais Recente",
        df["Ano"].max()
    )

st.divider()

# Seleção do curso
curso = st.selectbox(
    "Selecione o curso",
    ["Informática", "Agronomia", "Administração"]
)

# Escolha dos dados
if curso == "Informática":
    media = df["Inf_Media"]
    corte = df["Inf_Corte"]

elif curso == "Agronomia":
    media = df["Agr_Media"]
    corte = df["Agr_Corte"]

else:
    media = df["Adm_Media"]
    corte = df["Adm_Corte"]

# Gráfico
fig, ax = plt.subplots(figsize=(8, 4))

ax.plot(df["Ano"], media, marker="o", linewidth=2, label="Média")
ax.plot(df["Ano"], corte, marker="s", linewidth=2, label="Nota de Corte")

ax.set_title(f"Desempenho - {curso}")
ax.set_xlabel("Ano")
ax.set_ylabel("Nota")
ax.grid(True)
ax.legend()

st.pyplot(fig)

st.divider()

# Tabela
st.subheader("Dados Utilizados")

if curso == "Informática":
    tabela = pd.DataFrame({
        "Ano": df["Ano"],
        "Média": df["Inf_Media"],
        "Nota de Corte": df["Inf_Corte"]
    })

elif curso == "Agronomia":
    tabela = pd.DataFrame({
        "Ano": df["Ano"],
        "Média": df["Agr_Media"],
        "Nota de Corte": df["Agr_Corte"]
    })

else:
    tabela = pd.DataFrame({
        "Ano": df["Ano"],
        "Média": df["Adm_Media"],
        "Nota de Corte": df["Adm_Corte"]
    })

st.dataframe(tabela, use_container_width=True)

st.success("Dashboard carregado com sucesso!")
