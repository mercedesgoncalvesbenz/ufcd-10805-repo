# Leitura do número inteiro
numero = int(input("Introduz um número: "))

# Classificação do número consoante o seu sinal
if numero > 0:
    print("O número introduzido é positivo.")
elif numero < 0:
    print("O número introduzido é negativo.")
else:
    print("O número introduzido é nulo.")