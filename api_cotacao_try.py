
#Autor: Anderson Almeida
# Projeto: Uso de dicionário no consumo de API - Cotação

# requisição HTTP - GET
import requests

# Função para consultar cotação do dólar
def consultar_dolar():
    url = f'https://economia.awesomeapi.com.br/last/USD-BRL'
    resposta = requests.get(url, timeout=10)
    resposta.raise_for_status()
    dados = resposta.json()

    # variaveis das moedas
    valor_dolar = dados['USDBRL']['bid']

    return valor_dolar
    

# Função para converter reais em dólares
def converter_moeda(reais,valor_dolar):   
    dolares = reais/float(valor_dolar)
    return dolares

try:    
    # entrada de dados
    reais = float(input('Digite o valor em reais: '))


    if reais <= 0:
        print('Valor inválido. Digite valor positivo')
    else:
        valor_dolar = consultar_dolar()
        dolares = converter_moeda(reais, valor_dolar)
        print('\n----- COTAÇÃO DO DÓLAR ---')
        print(f'Cotação do dolar atual é: {valor_dolar}')
        
        print('\n----- CONVERSÃO DO DÓLAR ---')
        print(f'R$ {reais:.2f} equivale a US$ {dolares:.2f}')
except ValueError:
    print('ERRO!!! Digite um valor numerico positivo!' )
except requests.RequestException:
    print('Erro! Não foi possível consultar sua cotação.')