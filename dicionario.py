# Autor: Anderson Almeida
# Projeto: Dicionário

escola = {
    # chave: valor
    "salas":"sala_12",
    "localizacao":"P19",
    "qtd_lugares":"17",
    "caracteristica":"ti"
    }
# acessando dados de um dicionario
print(f'sala disponível: {escola["salas"]}')

# adicionando item no dicionario
escola["iluminacao"]="led"
print(f'Iluminação da sala: {escola["iluminacao"]}')