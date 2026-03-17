# detectar divisão por zero
try:
    numerador = float(input("Digite o numerador: "))
    denominador = float(input("Digite o denominador: "))
    resultado = numerador / denominador
except ZeroDivisionError:
    print("Erro: divisão por zero não é permitida")
else:
    print(" O resultado da divisão é:", resultado)