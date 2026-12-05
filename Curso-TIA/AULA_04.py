# # Exercício 1 - Contagem Regressiva

# numero = int(input("Digite um número: "))

# while numero >= 0:
#     print(numero)
#     numero -= 1

#---------------------------------------------------------

# # Exercício 2 - Validação de Preço

# preco = float(input("Digite o preço do produto: "))

# while preco <= 0:
#     preco = float(input("Digite o preço do produto novamente: "))

# print("Produto cadastrado com sucesso.")

#---------------------------------------------------------

# # Exercício 3 - Lista de Jogos

# jogos = [
#     "Minecraft",
#     "Terraria",
#     "Stardew Valley"
# ]

# jogo = input("Digite o nome de um jogo: ")
# jogos.append(jogo)

# jogo = input("Digite o nome de outro jogo: ")
# jogos.append(jogo)

# print("Lista completa:", jogos)
# print("Quantidade de jogos:", len(jogos))
# print("Primeiro jogo:", jogos[0])
# print("Último jogo:", jogos[-1])

#---------------------------------------------------------

# Exercício 4 - Controle de Estoque

# produtos = []

# while True:

#     produto = input("Digite o nome do produto ou 'fim': ")

#     if produto == "fim":
#         break

#     produtos.append(produto)

# print("Produtos cadastrados:")

# indice = 0

# while indice < len(produtos):
#     print(produtos[indice])
#     indice += 1

# print("Quantidade total:", len(produtos))

#---------------------------------------------------------

# Exercício 6 - Busca em Lista

# usuarios = [
#     "admin",
#     "maria",
#     "joao",
#     "pedro"
# ]

# nome = input("Digite o nome do usuário: ")

# indice = 0
# encontrado = False

# while indice < len(usuarios):

#     if usuarios[indice] == nome:
#         encontrado = True
#         break

#     indice += 1

# if encontrado == True:
#     print("Usuário encontrado.")
# else:
#     print("Usuário não encontrado.")

#---------------------------------------------------------

# Exercício 7 - Carrinho de Compras

# produtos = []
# precos = []

# while True:

#     produto = input("Digite o nome do produto ou 'sair': ")

#     if produto == "sair":
#         break

#     preco = float(input("Digite o preço do produto: "))

#     produtos.append(produto)
#     precos.append(preco)

# print("Quantidade de produtos:", len(produtos))
# print("Valor total da compra:", sum(precos))

# if len(produtos) > 0:

#     menor = min(precos)
#     maior = max(precos)

#     indice = 0

#     while indice < len(precos):

#         if precos[indice] == menor:
#             produto_barato = produtos[indice]

#         if precos[indice] == maior:
#             produto_caro = produtos[indice]

#         indice += 1

#     print("Produto mais barato:", produto_barato, "- R$", menor)
#     print("Produto mais caro:", produto_caro, "- R$", maior)