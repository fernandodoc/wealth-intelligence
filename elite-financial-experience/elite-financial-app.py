import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# 1. FUNÇÃO DE FORMATAÇÃO PARA O RELATÓRIO
def formatar_br(valor):
    """Formata número para o padrão brasileiro R$ 1.000,00 no relatório."""
    return f"R$ {valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")

# 2. CONFIGURAÇÃO DA PÁGINA
st.set_page_config(page_title="Elite Financial Intelligence", layout="wide")

# CSS para Terminal de Alta Performance
st.markdown("""
    <style>
    .main { background-color: #0e1117; color: white; }
    div[data-testid="stMetricValue"] { font-size: 2rem; color: #00ff41; }
    .stButton>button { width: 100%; background-color: #1ed760; color: black; font-weight: bold; height: 3.5em; border: none; }
    /* Ajuste para que o campo de número fique com visual limpo */
    input { color: #00ff41 !important; font-weight: bold !important; }
    </style>
    """, unsafe_allow_html=True)

st.title("🏛️ Elite Financial Intelligence")
st.markdown("### Inteligência Patrimonial | Wealth Management Terminal")
st.write("---")

# 3. FORMULÁRIO COM INPUTS NUMÉRICOS (Proteção contra texto)
with st.form("input_form"):
    st.write("### 📝 Dados para Diagnóstico Patrimonial")
    c1, c2, c3 = st.columns(3)
    
    with c1:
        # Usamos floats (25000.0) em vez de strings. 
        # O step=1000.0 facilita a vida do cliente de alta renda.
        receita = st.number_input("Receita Mensal Líquida", value=25000.0, step=1000.0, format="%.2f")
        patrimonio = st.number_input("Patrimônio Investido", value=300000.0, step=10000.0, format="%.2f")
    
    with c2:
        despesa = st.number_input("Despesa Mensal Média", value=15000.0, step=1000.0, format="%.2f")
        meta = st.number_input("Meta de Patrimônio", value=1000000.0, step=50000.0, format="%.2f")
        
    with c3:
        cdi = st.slider("Expectativa CDI (% a.a.)", 5.0, 22.0, 11.25) / 100
        ipca = st.slider("Expectativa IPCA (% a.a.)", 2.0, 10.0, 4.5) / 100

    enviar = st.form_submit_button("PROCESSAR INTELIGÊNCIA FINANCEIRA")

# 4. LÓGICA DE CÁLCULO
if enviar:
    # Como usamos st.number_input, as variáveis já são números (floats). 
    # Não precisamos mais da função 'converter_para_float'.
    
    excedente = receita - despesa
    savings_rate = (excedente / receita) if receita > 0 else 0
    juro_real_aa = ((1 + cdi) / (1 + ipca)) - 1
    perda_ipca_12m = (excedente * 12) * (1 - (1 / (1 + ipca)))
    
    st.write("## 📊 Resultado da Análise")
    k1, k2, k3 = st.columns(3)
    k1.metric("Capacidade de Aporte", formatar_br(excedente))
    k2.metric("Capacidade de poupança", f"{savings_rate:.1%}")
    k3.metric("Taxa de Juro Real (Alpha)", f"{juro_real_aa:.2%}")

    st.write("---")
    
    col_a, col_b = st.columns(2)
    
    with col_a:
        st.write("#### 🛡️ Alerta de Erosão Patrimonial")
        st.error(f"Sem alocação estratégica, a inflação corroerá {formatar_br(perda_ipca_12m)} do seu poder de compra em 1 ano.")
        
        # Gráfico de Impacto
        fig, ax = plt.subplots(figsize=(6, 4))
        fig.patch.set_facecolor('#0e1117')
        ax.set_facecolor('#0e1117')
        ax.bar(['Capital Nominal', 'Poder Real (IPCA)'], 
               [excedente*12, (excedente*12) - perda_ipca_12m], 
               color=['#2c3e50', '#e74c3c'])
        ax.tick_params(colors='white')
        st.pyplot(fig)

    with col_b:
        st.write("#### 🚀 Insight Estratégico") # Nome alterado conforme solicitado
        if savings_rate >= 0.3:
            st.success("Eficiência financeira de elite. Foco em diversificação global.")
        else:
            st.warning("Necessário ajuste no fluxo de caixa para preservação de capital.")
        
        # Projeção Financeira
        cdi_mensal = (1 + cdi)**(1/12) - 1
        meses = 0
        progresso = patrimonio
        while progresso < meta and meses < 480:
            progresso = (progresso + excedente) * (1 + cdi_mensal)
            meses += 1
        
        st.info(f"Objetivo de {formatar_br(meta)} estimado em **{meses // 12} anos**.")

    st.write("---")
    st.caption("Terminal de Inteligência Patrimonial | Acesso Restrito")
    st.caption("Em desenvolvimento | @ofernandodoc")