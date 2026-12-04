#Autor: Anderson Almeida
# Projeto: Uso de dicionário no consumo de API no Streamlit

#importação do streamlit
import streamlit as st

#título
st.title = ("ViaCep")

# requisição HTTP - GET
import requests

# Input de dados do CEP
cep = st.text_input('Digite seu CEP (somente números): ')

#botão
if st.button("Buscar CEP"):
# Acesso a URL
    url = f'https://viacep.com.br/ws/{cep}/json/'
    resposta = requests.get(url)
    dados = resposta.json()

    # Print
    st.text(f"Endereço: {dados['logradouro']}")
    st.text(f"Bairro: {dados['bairro']}")
    st.text(f"Cidade: {dados['localidade']}")
    st.text(f"Estado: {dados['uf']}")