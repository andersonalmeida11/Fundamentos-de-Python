#Autor: Anderson Almeida
# Projeto: Uso de dicionário no consumo de API

# requisição HTTP - GET
import requests

# Input de dados do CEP
cep = input('Digite seu CEP (somente números)')

# Acesso a URL
url = f'https://viacep.com.br/ws/18135125/json/'
resposta = requests.get(url)
dados = resposta.json()

# Print
