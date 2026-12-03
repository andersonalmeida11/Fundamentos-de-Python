#Projeto: Listas
#Autor: Anderson Almeida

#Lista de desejos
#               0         1       2       3
desejos = ['dinheiro', 'carro', 'ps5', 'viagem']

print(desejos)

# adicionar item na lista

desejos.append('mac')
print(desejos)

# alterar conteudo de uma posição
# mudar 'carro' para 'bmw'

desejos[1] = 'bmw'
print(desejos)

# deletar item da lista
# excluir bmw
del desejos[1]
print(desejos)

# inserir um novo desejo na posição 1
desejos.insert(1, 'dodge')
print(desejos)

# ordenar lista
desejos.sort()
print(desejos)