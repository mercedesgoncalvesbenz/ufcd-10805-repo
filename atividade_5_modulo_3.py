# Tarefa 1: Tabuada da multiplicação (1 a 10)
print("--- Tarefa 1: Tabuada de multiplicação ---")
numero_tabuada = int(input("Introduz um número inteiro: "))

for i in range(1, 11):
    print(f"{numero_tabuada} x {i} = {numero_tabuada * i}")


# Tarefa 2: Contar números pares entre dois números inteiros
print("\n--- Tarefa 2: Contar números pares num intervalo ---")
inicio = int(input("Introduz o número inicial: "))
fim = int(input("Introduz o número final: "))

if inicio > fim:
    inicio, fim = fim, inicio

contador_pares = 0
for n in range(inicio, fim + 1):
    if n % 2 == 0:
        contador_pares += 1

print(f"Entre {inicio} e {fim} há {contador_pares} números pares.")