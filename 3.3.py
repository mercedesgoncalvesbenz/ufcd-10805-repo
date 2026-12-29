def tarefa_1_media():
    print("--- Tarefa 1: Média de duas avaliações ---")
    while True:
        try:
            nota1 = float(input("Introduz a 1.ª avaliação (0 a 20): "))
            nota2 = float(input("Introduz a 2.ª avaliação (0 a 20): "))
            if 0 <= nota1 <= 20 and 0 <= nota2 <= 20:
                break
            print("Erro: ambas as avaliações devem estar entre 0 e 20.")
        except ValueError:
            print("Erro: introduz valores numéricos válidos.")

    media = (nota1 + nota2) / 2
    print(f"Média: {media:.2f}")

    if nota1 == nota2:
        print("As duas avaliações são iguais.")


def tarefa_2_intervalo():
    print("\n--- Tarefa 2: Números entre dois inteiros ---")
    while True:
        try:
            inicio = int(input("Introduz o número inicial (menor): "))
            fim = int(input("Introduz o número final (maior): "))
            if inicio < fim:
                break
            print("Erro: o número inicial tem de ser menor do que o número final.")
        except ValueError:
            print("Erro: introduz números inteiros válidos.")

    for numero in range(inicio, fim + 1):
        print(f"{numero} | ", end="")
    print()


def tarefa_3_numero_primo():
    print("\n--- Tarefa 3: Verificar número primo ---")
    while True:
        try:
            num = int(input("Introduz um número inteiro: "))
            break
        except ValueError:
            print("Erro: introduz um número inteiro válido.")

    if num <= 1:
        print("O número introduzido não é primo.")
        return

    eh_primo = True
    divisor = 2
    while divisor * divisor <= num:
        if num % divisor == 0:
            eh_primo = False
            break
        divisor += 1

    if eh_primo:
        print("O número introduzido é primo.")
    else:
        print("O número introduzido não é primo.")


if __name__ == "__main__":
    tarefa_1_media()
    tarefa_2_intervalo()
    tarefa_3_numero_primo()