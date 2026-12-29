# Tarefa 1: Pedir um número inteiro e verificar se está entre 0 e 120
def tarefa_1_validar_numero():
    print("--- Tarefa 1: Validar número inteiro (0 a 120) ---")
    try:
        numero = int(input("Introduz um número inteiro (0 a 120): "))
        if 0 <= numero <= 120:
            print(f"Número válido: {numero}")
        else:
            print("Erro: o número deve estar entre 0 e 120.")
    except ValueError:
        print("Erro: o valor introduzido não é um número inteiro válido.")


# Tarefa 2: Pedir dois números inteiros e calcular a divisão com tratamento de erros
def tarefa_2_divisao():
    print("\n--- Tarefa 2: Divisão de dois números inteiros ---")
    try:
        num1 = int(input("Introduz o primeiro número inteiro: "))
        num2 = int(input("Introduz o segundo número inteiro: "))
        resultado = num1 / num2
    except ValueError:
        print("Erro: ambos os valores devem ser números inteiros.")
    except ZeroDivisionError:
        print("Erro: divisão por zero não é permitida.")
    else:
        print(f"Divisão realizada com sucesso! Resultado: {resultado}")
    finally:
        print("Fim da tentativa de divisão.")


if __name__ == "__main__":
    tarefa_1_validar_numero()
    tarefa_2_divisao()