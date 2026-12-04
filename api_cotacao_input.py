#Autor: Anderson Almeida
# Projeto: Uso de dicionário no consumo de API - Cotação

# requisição HTTP - GET
import requests

# entrada de dados
reais = float(input('Digite o valor em reais: '))


# Acesso a URL
url = f'https://economia.awesomeapi.com.br/last/USD-BRL'
resposta = requests.get(url)
dados = resposta.json()

# variaveis das moedas
valor_dolar = dados['USDBRL']['bid']


# Print
print(f"Cotação atual do dólar: {valor_dolar}")

# Conversão
dolares = reais/float(valor_dolar)
print(f'R$ {reais} equivale a US$ {dolares:.2f}')