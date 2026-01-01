import streamlit as st
import pandas as pd
import numpy as np
import time
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime

# --- CONFIGURAÇÃO DA PÁGINA (Cyberpunk Style) ---
st.set_page_config(
    page_title="CENTRAL DE COMANDO [PETERSORN]",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Estilo CSS Customizado (Matrix/Hacker Theme)
st.markdown("""
    <style>
    .stApp {
        background-color: #0e1117;
        color: #00ff41;
    }
    h1, h2, h3 {
        color: #00ff41 !important;
        font-family: 'Courier New', Courier, monospace;
        text-shadow: 0 0 5px #00ff41;
    }
    .metric-card {
        background-color: #161b22;
        border: 1px solid #30363d;
        padding: 20px;
        border-radius: 10px;
        box-shadow: 0 0 10px rgba(0, 255, 65, 0.2);
    }
    </style>
    """, unsafe_allow_html=True)

# --- CABEÇALHO ---
col1, col2 = st.columns([3, 1])
with col1:
    st.title("📟 CENTRAL DE COMANDO // IA AUTOMATION")
    st.markdown("`SYSTEM STATUS: ONLINE` | `USER: PETERSON` | `ACCESS: ADMIN`")
with col2:
    st.image("https://media.giphy.com/media/QssGEmpjgu8UU/giphy.gif", width=100) # Matrix rain gif

st.divider()

# --- MÉTRICAS EM TEMPO REAL (Métricas da sua "Empresa") ---
c1, c2, c3, c4 = st.columns(4)

with c1:
    st.metric(label="PROJETOS ATIVOS", value="4", delta="+1 (Hoje)")
with c2:
    st.metric(label="BOTS RODANDO", value="3", delta="Online")
with c3:
    st.metric(label="FATURAMENTO ESTIMADO (Dev)", value="R$ 10.450,00", delta="+5%")
with c4:
    st.metric(label="GITHUB COMMITS", value="142", delta="+12")

st.divider()

# --- PAINEL VISUAL ---
col_graf1, col_graf2 = st.columns([2, 1])

with col_graf1:
    st.subheader("📡 Atividade da Rede Neural (Bots)")
    # Simulando dados de atividade
    chart_data = pd.DataFrame(
        np.random.randn(20, 3),
        columns=['SEO_Bot', 'FinTech_API', 'Auto_Mestre'])
    
    st.line_chart(chart_data)

with col_graf2:
    st.subheader("🎯 Objetivos Conquistados")
    fig = go.Figure(data=[go.Pie(labels=['Backend', 'Automação', 'SEO', 'DevOps'], 
                                 values=[40, 30, 20, 10], 
                                 hole=.3)])
    fig.update_layout(paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)', font=dict(color="white"))
    st.plotly_chart(fig, use_container_width=True)

# --- LOG DE SISTEMA ---
st.subheader("💾 System Logs")
log_text = st.empty()

# Simulação de Logs rodando
logs = [
    "[15:45:01] Mestre_Automacao verifica novos scripts...",
    "[15:45:05] FinTech_API recebeu request POST /transacao...",
    "[15:45:12] SEO_Bot gerou 5 novas hashtags virais...",
    "[15:45:20] Backup diario realizado com sucesso.",
    "[15:45:25] Monitorando vagas de emprego (Salario > 10k)...",
    "[15:45:30] Otimizando perfil do GitHub..."
]

st.code("\n".join(logs), language="bash")

# --- BOTÃO DE AÇÃO ---
if st.button("🚀 INICIAR PROTOCOLO DE EXPANSÃO"):
    with st.spinner('Criando novo microserviço...'):
        time.sleep(2)
    st.success("Módulo de Expansão Ativado! IA buscando novas oportunidades.")
    st.balloons()
