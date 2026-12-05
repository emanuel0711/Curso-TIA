#-------------------------------------------------------

# Exercício 1 - Dias da Semana

# dia = input("Digite um número de 1 a 7: ").strip()

# match dia:
#     case "1":
#         print("Segunda-feira")
#     case "2":
#         print("Terça-feira")
#     case "3":
#         print("Quarta-feira")
#     case "4":
#         print("Quinta-feira")
#     case "5":
#         print("Sexta-feira")
#     case "6":
#         print("Sábado")
#     case "7":
#         print("Domingo")
#     case _:
#         print("Dia inválido.")

#-------------------------------------------------------

# Exercício 2 - Comandos de um Assistente

# comando = input("Digite um comando: ").strip().lower()

# match comando:
#     case "oi" | "olá":
#         print("Olá! Como posso ajudar?")
#     case "ajuda" | "?":
#         print("Comandos disponíveis: oi, olá, ajuda, ?, sair, 0")
#     case "sair" | "0":
#         print("Até logo!")
#     case _:
#         print("Comando desconhecido.")

#-------------------------------------------------------

# Exercício 3 - Menu de Estudos

# while True:
#     print("\n=== MENU DE ESTUDOS ===")
#     print("1 - Mostrar uma dica sobre Python")
#     print("2 - Mostrar uma dica sobre inteligência artificial")
#     print("3 - Mostrar uma mensagem de incentivo")
#     print("0 - Sair")

#     opcao = input("Escolha uma opção: ").strip()

#     match opcao:
#         case "1":
#             print("Dica: cuide da indentação do seu código.")
#         case "2":
#             print("Dica: sempre confira as respostas de uma inteligência artificial.")
#         case "3":
#             print("Continue praticando, você está indo bem!")
#         case "0":
#             print("Encerrando o programa...")
#             break
#         case _:
#             print("Opção inválida. Tente novamente.")

#-------------------------------------------------------

# Exercício 4 - Cadastro de Alunos

# alunos = []

# while True:
#     print("\n=== CADASTRO DE ALUNOS ===")
#     print("1 - Cadastrar aluno")
#     print("2 - Listar alunos")
#     print("3 - Mostrar quantidade de alunos")
#     print("0 - Sair")

#     opcao = input("Escolha uma opção: ").strip()

#     match opcao:
#         case "1":
#             nome = input("Digite o nome do aluno: ").strip()

#             if nome == "":
#                 print("O nome não pode ficar vazio.")
#             else:
#                 alunos.append(nome)
#                 print("Aluno cadastrado com sucesso.")

#         case "2":
#             if len(alunos) == 0:
#                 print("Nenhum aluno cadastrado.")
#             else:
#                 print("Alunos cadastrados:")
#                 for aluno in alunos:
#                     print(f"- {aluno}")

#         case "3":
#             print(f"Quantidade de alunos: {len(alunos)}")

#         case "0":
#             print("Encerrando o programa...")
#             break

#         case _:
#             print("Opção inválida.")

#-------------------------------------------------------

# Exercício 5 - Lista de Compras

# produtos = []

# while True:
#     print("\n=== LISTA DE COMPRAS ===")
#     print("1 - Adicionar produto")
#     print("2 - Listar produtos")
#     print("3 - Remover produto pelo nome")
#     print("4 - Mostrar quantidade de produtos")
#     print("0 - Sair")

#     opcao = input("Escolha uma opção: ").strip().lower()

#     match opcao:
#         case "1":
#             produto = input("Digite o produto: ").strip()

#             if produto == "":
#                 print("O produto não pode ficar vazio.")
#             else:
#                 produtos.append(produto)
#                 print("Produto adicionado com sucesso.")

#         case "2":
#             if len(produtos) == 0:
#                 print("Nenhum produto cadastrado.")
#             else:
#                 print("Produtos cadastrados:")
#                 for produto in produtos:
#                     print(f"- {produto}")

#         case "3":
#             produto = input("Digite o nome do produto a remover: ").strip()

#             if produto in produtos:
#                 produtos.remove(produto)
#                 print("Produto removido com sucesso.")
#             else:
#                 print("Produto não encontrado.")

#         case "4":
#             print(f"Quantidade de produtos: {len(produtos)}")

#         case "0" | "sair":
#             print("Encerrando o programa...")
#             break

#         case _:
#             print("Opção inválida.")

#-------------------------------------------------------

# Exercício 6 - Classificando Resultados

# resultados = ["positivo", "negativo", "positivo", "neutro", "erro", "negativo"]

# positivos = 0
# negativos = 0
# neutros = 0
# desconhecidos = 0

# for resultado in resultados:
#     match resultado:
#         case "positivo":
#             positivos += 1
#         case "negativo":
#             negativos += 1
#         case "neutro":
#             neutros += 1
#         case _:
#             desconhecidos += 1

# print("Positivos:", positivos)
# print("Negativos:", negativos)
# print("Neutros:", neutros)
# print("Desconhecidos:", desconhecidos)

#-------------------------------------------------------

# Exercício 7 - Menu de Estatísticas

# notas = [7.5, 8.0, 5.5, 9.0, 6.5]

# while True:
#     print("\n=== MENU DE ESTATÍSTICAS ===")
#     print("1 - Listar notas")
#     print("2 - Mostrar média")
#     print("3 - Mostrar maior nota")
#     print("4 - Mostrar menor nota")
#     print("0 - Sair")

#     opcao = input("Escolha uma opção: ").strip()

#     match opcao:
#         case "1":
#             for nota in notas:
#                 print(f"- {nota}")
#         case "2":
#             print("Média:", sum(notas) / len(notas))
#         case "3":
#             print("Maior nota:", max(notas))
#         case "4":
#             print("Menor nota:", min(notas))
#         case "0":
#             print("Encerrando o programa...")
#             break
#         case _:
#             print("Opção inválida.")