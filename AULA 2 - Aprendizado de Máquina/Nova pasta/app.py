import streamlit as st
import pandas as pd



df =  pd.read_csv('vendas.csv')


st.title('MEU SITE')
st.header('Caio ')
st.write('18')


d =  pd.DataFrame(df)



email =  st.text_input('Digite seu e-mail')


if st.button( 'mostrar'):
    st.info(email)
    st.bar_chart(d, x = 'vendedor', y = 'vendas')
    # st.map(d)

