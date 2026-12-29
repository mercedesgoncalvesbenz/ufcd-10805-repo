# Tarefa 1: Pedir dois números inteiros e indicar o maior (ou se são iguais)
print("--- Tarefa 1: Maior de dois números ---")
num1 = int(input("Introduz o primeiro número inteiro: "))
num2 = int(input("Introduz o segundo número inteiro: "))

if num1 > num2:
    print(f"O maior número é: {num1}")
elif num2 > num1:
    print(f"O maior número é: {num2}")
else:
    print("Os dois números são iguais.")


# Tarefa 2: Ler dois números inteiros e indicar se são pares ou ímpares
print("\n--- Tarefa 2: Par ou ímpar ---")
for i in range(2):
    numero = int(input("Introduz um número: "))
    if numero % 2 == 0:
        print("O número introduzido é par.")
    else:
        print("O número introduzido é ímpar.")