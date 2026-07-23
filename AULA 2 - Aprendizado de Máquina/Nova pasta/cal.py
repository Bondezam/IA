import streamlit as st


st.header('CALCULADORA')


n1  = st.number_input('numero 1 ')
n2  = st.number_input('numero 2 ')



if st.button('Calcular'):
   soma  =  n1  +  n2
   st.info(soma)


