#Autor: Anderson Almeida
#Projeto Loop For - Fatorial -> Streamlit

#streamlit
import streamlit as st

#titulo
st.title("Cálculo de Fatorial")

#input de dados
num = int(input("Digite o fatorial desejado: "))
fatorial = 1
#botão
#if st.button("Calcular Fatorial"):
for i in range (1,num+1):
#fatorial de 6! = 6*5*4*3*2*1
    fatorial = fatorial * i
#print(f'A variável "num" vale: {num} e o fatorial vale: {fatorial}')
print(f'O valor do fatorial é: {fatorial}')