# valida_conversao.py

try:
    numero = int(input("Digite um número inteiro: "))
except ValueError:
    print("Erro: você deve digitar um número inteiro")
else:
    print("Você digitou o número:", numero)
finally:
    print("Programa finalizado.")