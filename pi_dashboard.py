import streamlit as st
import pandas as pd
import plotly.express as px
import numpy as np

# --- Configurações do Dashboard ---
st.set_page_config(page_title="PI - Dashboard de Riscos Ocupacionais", layout="wide")

# --- 1. Geração de Dados Simulados (A parte que simplifica o projeto) ---
@st.cache_data
def generate_simulated_data(n_rows=500):
    np.random.seed(42)
    data = {
        'Setor': np.random.choice(['Construção Civil', 'Indústria Manufatureira', 'Serviços de Saúde', 'Transporte', 'Comércio'], n_rows),
        'Tipo_Acidente': np.random.choice(['Queda', 'Corte', 'Impacto', 'Ergonomia', 'Químico', 'Ruído'], n_rows),
        'Gravidade': np.random.choice(['Leve', 'Moderada', 'Grave', 'Fatal'], n_rows, p=[0.6, 0.25, 0.1, 0.05]),
        'Custo_Estimado_R$': np.random.randint(100, 50000, n_rows),
        'Mes': np.random.choice(['Jan', 'Fev', 'Mar', 'Abr', 'Mai', 'Jun', 'Jul'], n_rows)
    }
    df = pd.DataFrame(data)
    return df

df = generate_simulated_data(n_rows=1000)

# --- 2. Interface do Dashboard ---
st.title("📊 Projeto Integrado: Análise de Riscos Ocupacionais e Acidentes")
st.markdown("Este dashboard simula dados de acidentes para análise de segurança no trabalho.")

# --- 3. Barra Lateral para Filtros ---
st.sidebar.header("Filtros de Análise")
setor_filter = st.sidebar.multiselect(
    "Filtrar por Setor", 
    options=df['Setor'].unique(), 
    default=df['Setor'].unique()
)

gravidade_filter = st.sidebar.multiselect(
    "Filtrar por Gravidade",
    options=df['Gravidade'].unique(),
    default=['Leve', 'Moderada', 'Grave']
)

# Aplicar filtros
df_filtered = df[df['Setor'].isin(setor_filter)]
df_filtered = df_filtered[df_filtered['Gravidade'].isin(gravidade_filter)]

# --- 4. Métricas de Resumo (KPIs) ---
st.subheader("Métricas Principais do Período Selecionado")

col1, col2, col3 = st.columns(3)
col1.metric("Total de Acidentes", f"{len(df_filtered):,.0f}")
col2.metric("Custo Total Estimado (R$)", f"R$ {df_filtered['Custo_Estimado_R$'].sum():,.2f}")
col3.metric("Acidentes Fatais (Simulados)", f"{len(df_filtered[df_filtered['Gravidade'] == 'Fatal']):.0f}")


# --- 5. Visualizações Gráficas ---
st.subheader("Análise Detalhada")

fig_tipo = px.histogram(
    df_filtered, 
    x='Tipo_Acidente', 
    color='Gravidade', 
    title='Contagem de Acidentes por Tipo e Gravidade',
    barmode='group'
)
st.plotly_chart(fig_tipo, use_container_width=True)


fig_setor = px.pie(
    df_filtered, 
    names='Setor', 
    values='Custo_Estimado_R$', 
    title='Proporção de Custos por Setor Econômico',
    hole=0.4
)
st.plotly_chart(fig_setor, use_container_width=True)

st.subheader("Dados Utilizados (Amostra)")
st.dataframe(df_filtered.head(20))
