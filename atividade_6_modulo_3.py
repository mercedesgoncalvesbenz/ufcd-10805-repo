# Tarefa 1: Funções de saudação consoante a hora do dia
def bom_dia():
    print("Bom dia")


def boa_tarde():
    print("Boa tarde")


def boa_noite():
    print("Boa noite")


def executar_tarefa_1():
    print("--- Tarefa 1: Saudação por hora ---")
    while True:
        try:
            hora = int(input("Introduz a hora do dia (0 a 23): "))
            if 0 <= hora <= 23:
                break
            print("Erro: introduz uma hora entre 0 e 23.")
        except ValueError:
            print("Erro: introduz um número inteiro válido.")

    if 6 <= hora <= 12:
        bom_dia()
    elif 13 <= hora <= 19:
        boa_tarde()
    else:
        boa_noite()


# Tarefa 2: Função maior
def maior(a, b):
    if a > b:
        return f"O maior número é: {a}"
    if b > a:
        return f"O maior número é: {b}"
    return "Os dois números são iguais."


def executar_tarefa_2():
    print("\n--- Tarefa 2: Maior de dois números ---")
    num1 = float(input("Introduz o primeiro número: "))
    num2 = float(input("Introduz o segundo número: "))
    print(maior(num1, num2))


# Tarefa 3: Função tabuada
def tabuada(numero):
    for i in range(1, 11):
        print(f"{numero} x {i} = {numero * i}")


def executar_tarefa_3():
    print("\n--- Tarefa 3: Tabuada ---")
    n = int(input("Introduz um número inteiro para a tabuada: "))
    tabuada(n)


if __name__ == "__main__":
    executar_tarefa_1()
    executar_tarefa_2()
    executar_tarefa_3()
    