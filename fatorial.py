#Autor: Anderson Almeida
#Projeto Loop while - Fatorial -> Streamlit

#streamlit
import streamlit as st

#titulo
st.title("Cálculo de Fatorial")

#input de dados
num = st.number_input("Digite o fatorial desejado: ")
fatorial = 1
#botão
if st.button("Calcular Fatorial"):
    while num > 0:
    #fatorial de 6! = 6*5*4*3*2*1
        fatorial = fatorial * num
        num = num - 1
    #print(f'A variável "num" vale: {num} e o fatorial vale: {fatorial}')
    st.success(f'O valor do fatorial é: {fatorial}')