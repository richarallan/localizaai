import streamlit as st
import pandas as pd
import time

# Configuração da página
st.set_page_config(page_title="Monitor RFID", layout="wide")

st.title("🛡️ Sistema de Rastreamento Patrimonial - POC")

# Simulando um "Banco de Dados" (Equipamentos)
data = {
    'ID': ['E001', 'E002', 'E003', 'E004'],
    'Equipamento': ['Notebook Dell', 'Projetor Sony', 'Câmera Canon', 'Microscópio'],
    'Local_Autorizado': ['Sala A', 'Laboratório 1', 'Sala A', 'Laboratório 2'],
    'Local_Atual': ['Sala A', 'Corredor', 'Sala A', 'Laboratório 2'] # 'Corredor' vai disparar o alerta
}

df = pd.DataFrame(data)

# Lógica de Alerta
def check_status(row):
    if row['Local_Atual'] != row['Local_Autorizado']:
        return "🚨 ALERTA"
    return "✅ OK"

df['Status'] = df.apply(check_status, axis=1)

# Interface
col1, col2 = st.columns([2, 1])

with col1:
    st.subheader("Monitoramento em Tempo Real")
    st.dataframe(df, use_container_width=True)

with col2:
    st.subheader("Logs de Eventos")
    alertas = df[df['Status'] == "🚨 ALERTA"]
    if not alertas.empty:
        st.error(f"ATENÇÃO: {len(alertas)} itens fora de posição!")
        st.write(alertas[['Equipamento', 'Local_Atual']])
    else:
        st.success("Tudo em conformidade.")

# Simulação de atualização (para a demonstração)
if st.button("Atualizar Dados dos Sensores"):
    st.rerun()