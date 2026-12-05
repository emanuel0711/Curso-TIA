#-------------------------------------------------------

# Exercício 1 - Mensagem de Abertura

# def mostrar_abertura():
#     print("Curso de Python")
#     print("Seja bem-vindo!")


# mostrar_abertura()
# mostrar_abertura()

#-------------------------------------------------------

# Exercício 2 - Apresentação do Aluno

# def apresentar_aluno(nome, curso):
#     print(f"{nome} estuda {curso}.")


# nome_aluno = input("Digite seu nome: ").strip()
# curso_aluno = input("Digite seu curso: ").strip()

# apresentar_aluno(nome_aluno, curso_aluno)

# apresentar_aluno(curso="Python", nome="Bruno")

#-------------------------------------------------------

# Exercício 3 - Calculando uma Área

# def calcular_area_retangulo(base, altura):
#     return base * altura


# base = float(input("Digite a base: "))
# altura = float(input("Digite a altura: "))

# area = calcular_area_retangulo(base, altura)

# print("Área do retângulo:", area)

#-------------------------------------------------------

# Exercício 4 - Verificando Números Pares

# def eh_par(numero):
#     return numero % 2 == 0


# numeros = [0, 7, 10, -4]

# for numero in numeros:
#     if eh_par(numero):
#         print(f"{numero} é par.")
#     else:
#         print(f"{numero} é ímpar.")

#-------------------------------------------------------

# Exercício 5 - Saudação Personalizada

# def saudar(nome, saudacao="Olá"):
#     return f"{saudacao}, {nome}!"


# print(saudar("Ana"))
# print(saudar("Bruno", "Boa noite"))

#-------------------------------------------------------

# Exercício 6 - Média de uma Lista

# def calcular_media(notas):
#     if len(notas) == 0:
#         return None

#     return sum(notas) / len(notas)


# def mostrar_resultado(notas):
#     resultado = calcular_media(notas)

#     if resultado is None:
#         print("Lista vazia, não há média.")
#     else:
#         print("Média:", resultado)


# mostrar_resultado([8.0, 6.0, 10.0])
# mostrar_resultado([0.0, 0.0])
# mostrar_resultado([])

#-------------------------------------------------------

# Exercício 7 - Contando Classificações

# def contar_classificacao(previsoes, categoria):
#     contador = 0

#     for previsao in previsoes:
#         if previsao == categoria:
#             contador += 1

#     return contador


# previsoes = ["gato", "cachorro", "gato", "pássaro", "gato"]

# print("gato:", contar_classificacao(previsoes, "gato"))
# print("cachorro:", contar_classificacao(previsoes, "cachorro"))
# print("peixe:", contar_classificacao(previsoes, "peixe"))

#-------------------------------------------------------