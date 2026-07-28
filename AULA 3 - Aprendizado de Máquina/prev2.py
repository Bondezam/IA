import streamlit as st
import pandas as pd
from sklearn.linear_model import LinearRegression


st.header("Previsão de Vendas")


# Dados: [Investimento em Marketing] -> Faturamento
dados_vendas = pd.DataFrame({
    'investimento': [100, 200, 300, 400, 500, 600],
    'faturamento': [1200, 2500, 3200, 4800, 5100, 6300]
})


# objetivo: previsão de FATURAMENTO baseado nos investimentos


modelo_faturamento = LinearRegression() 


modelo_faturamento.fit(dados_vendas[['investimento']], dados_vendas['faturamento'])


investimento =  st.number_input('Valor do investimento: ',value = 0.1)


previsao_fat =  modelo_faturamento.predict([[investimento]])




st.write(f'previsao: R$ {previsao_fat[0]:.2f}')