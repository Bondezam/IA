import streamlit as st
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.tree import DecisionTreeClassifier
st.header("Previsão de Vendas")


# objetivo: previsão de FATURAMENTO baseado nos investimentos
dados_ = pd.read_csv('prevdados.csv')
print(dados_)

x  =  list(dados_['faturamento'])
print(x)
y  = list(dados_['investimento'])
print(y)

dados = pd.DataFrame({
'investimento':y,
'faturamento':x
})

print(dados)
st.scatter_chart(dados, y = 'investimento', x= 'faturamento')
modelo_investimento = DecisionTreeClassifier() 
modelo_investimento.fit(dados[['investimento']], dados['faturamento'])


investimento_valor = st.number_input('Digite o valor do investimento ')
faturamento_final = modelo_investimento.predict([[investimento_valor]])
print(faturamento_final)

st.metric(f'Resultado ' ,f'{min(faturamento_final[0],6300):.1f}')