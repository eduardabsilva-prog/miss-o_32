# acessa_indice.py
try:
    nome = input("Digite seu nome: ")
    print("Olá, " + nome + "!")
    lista = [1, 2, 3, 4, 5]
    indice = int(input("Digite o índice do " \
    "elemento que deseja acessar: "))
    elemento = lista[indice]
except IndexError:
    print("Erro: índice fora do intervalo da lista")
else:
        print("O elemento no índice", indice, "é:", elemento)