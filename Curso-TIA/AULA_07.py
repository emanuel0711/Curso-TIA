#-------------------------------------------------------

# Exercício 1 - Cadastro de Livros

# class Livro:
#     def __init__(self, titulo, autor):
#         self.titulo = titulo
#         self.autor = autor


# livro1 = Livro("Dom Casmurro", "Machado de Assis")
# livro2 = Livro("O Cortiço", "Aluísio Azevedo")

# print(livro1.titulo, "-", livro1.autor)
# print(livro2.titulo, "-", livro2.autor)

# livro1.titulo = "Memórias Póstumas de Brás Cubas"

# print("Depois da alteração:")
# print(livro1.titulo, "-", livro1.autor)
# print(livro2.titulo, "-", livro2.autor)

#-------------------------------------------------------

# Exercício 2 - Apresentação de um Produto

# class Produto:
#     def __init__(self, nome, preco):
#         self.nome = nome
#         self.preco = preco

#     def resumo(self):
#         return f"{self.nome} - R$ {self.preco:.2f}"


# produto = Produto("Caderno", 15.5)

# print(produto.resumo())

#-------------------------------------------------------

# Exercício 3 - Contador

# class Contador:
#     def __init__(self):
#         self.valor = 0

#     def incrementar(self):
#         self.valor += 1

#     def zerar(self):
#         self.valor = 0


# contador1 = Contador()
# contador2 = Contador()

# contador1.incrementar()
# contador1.incrementar()
# contador1.incrementar()

# print("Contador 1:", contador1.valor)
# print("Contador 2:", contador2.valor)

# contador1.zerar()

# print("Contador 1 depois de zerar:", contador1.valor)

#-------------------------------------------------------

# Exercício 4 - Retângulo

# class Retangulo:
#     def __init__(self, base, altura):
#         self.base = base
#         self.altura = altura

#     def calcular_area(self):
#         return self.base * self.altura

#     def calcular_perimetro(self):
#         return 2 * (self.base + self.altura)


# retangulo = Retangulo(5, 3)

# print("Área:", retangulo.calcular_area())
# print("Perímetro:", retangulo.calcular_perimetro())

#-------------------------------------------------------

# Exercício 5 - Aluno com Notas

# class Aluno:
#     def __init__(self, nome):
#         self.nome = nome
#         self.notas = []

#     def adicionar_nota(self, nota):
#         if nota >= 0 and nota <= 10:
#             self.notas.append(nota)
#             return True

#         return False

#     def calcular_media(self):
#         if len(self.notas) == 0:
#             return None

#         return sum(self.notas) / len(self.notas)


# def mostrar_aluno(aluno):
#     media = aluno.calcular_media()

#     if media is None:
#         print(f"{aluno.nome}: sem notas.")
#     else:
#         print(f"{aluno.nome}: notas {aluno.notas}, média {media}")


# aluno1 = Aluno("Ana")
# aluno2 = Aluno("Bruno")

# print("Nota 8:", aluno1.adicionar_nota(8))
# print("Nota 6:", aluno1.adicionar_nota(6))
# print("Nota -1:", aluno1.adicionar_nota(-1))
# print("Nota 11:", aluno1.adicionar_nota(11))

# mostrar_aluno(aluno1)
# mostrar_aluno(aluno2)

#-------------------------------------------------------

# Exercício 6 - Resultados de Classificação

# class ResultadoClassificacao:
#     def __init__(self, categoria, confianca):
#         self.categoria = categoria
#         self.confianca = confianca

#     def eh_confiavel(self, limite=0.8):
#         return self.confianca >= limite


# resultados = [
#     ResultadoClassificacao("gato", 0.95),
#     ResultadoClassificacao("cachorro", 0.8),
#     ResultadoClassificacao("pássaro", 0.6)
# ]

# for resultado in resultados:
#     print(resultado.categoria, resultado.eh_confiavel())

#-------------------------------------------------------

# Exercício 7 - Reabrindo Tarefas

# class Tarefa:
#     def __init__(self, descricao):
#         self.descricao = descricao
#         self.concluida = False

#     def concluir(self):
#         self.concluida = True

#     def reabrir(self):
#         self.concluida = False

#     def resumo(self):
#         if self.concluida:
#             situacao = "Concluída"
#         else:
#             situacao = "Pendente"

#         return f"{self.descricao} - {situacao}"


# def mostrar_menu():
#     print("\n=== SISTEMA DE TAREFAS ===")
#     print("1 - Adicionar tarefa")
#     print("2 - Listar tarefas")
#     print("3 - Concluir tarefa pela descrição")
#     print("4 - Mostrar quantidade de pendentes")
#     print("5 - Reabrir tarefa pela descrição")
#     print("0 - Sair")


# def buscar_tarefa(tarefas, descricao):
#     for tarefa in tarefas:
#         if tarefa.descricao.lower() == descricao.lower():
#             return tarefa

#     return None


# tarefas = []

# while True:
#     mostrar_menu()
#     opcao = input("Escolha uma opção: ").strip().lower()

#     match opcao:
#         case "1":
#             descricao = input("Digite a tarefa: ").strip()

#             if descricao == "":
#                 print("A descrição não pode ficar vazia.")
#             elif buscar_tarefa(tarefas, descricao) is not None:
#                 print("Já existe uma tarefa com essa descrição.")
#             else:
#                 tarefas.append(Tarefa(descricao))
#                 print("Tarefa adicionada.")

#         case "2":
#             if len(tarefas) == 0:
#                 print("Nenhuma tarefa cadastrada.")
#             else:
#                 for tarefa in tarefas:
#                     print(tarefa.resumo())

#         case "3":
#             descricao = input("Digite a tarefa a concluir: ").strip()
#             tarefa = buscar_tarefa(tarefas, descricao)

#             if tarefa is None:
#                 print("Tarefa não encontrada.")
#             elif tarefa.concluida:
#                 print("Essa tarefa já foi concluída.")
#             else:
#                 tarefa.concluir()
#                 print("Tarefa concluída.")

#         case "4":
#             pendentes = 0
#             for tarefa in tarefas:
#                 if not tarefa.concluida:
#                     pendentes += 1

#             print(f"Tarefas pendentes: {pendentes}")

#         case "5":
#             descricao = input("Digite a tarefa a reabrir: ").strip()
#             tarefa = buscar_tarefa(tarefas, descricao)

#             if tarefa is None:
#                 print("Tarefa não encontrada.")
#             elif not tarefa.concluida:
#                 print("Essa tarefa já está pendente.")
#             else:
#                 tarefa.reabrir()
#                 print("Tarefa reaberta.")

#         case "0" | "sair":
#             print("Encerrando o sistema...")
#             break

#         case _:
#             print("Opção inválida.")

#-------------------------------------------------------