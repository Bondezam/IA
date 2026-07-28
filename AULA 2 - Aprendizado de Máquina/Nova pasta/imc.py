import streamlit 


streamlit.header('Calcule seu Imc')

n1 = streamlit.number_imput('Coloque sua altura')
n2 = streamlit.number_imput('Coloque seu peso')


if streamlit.button('Calcular'):
    if n1 > 0 and n2 > 0:
        imc = n1 / (n2 ** 2)

