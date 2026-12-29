# Tarefa 1: Classe aluno com nome, número e nota
class aluno:
    def __init__(self, nome, numero, nota, disciplina="Disciplina"):
        self.nome = nome
        self.numero = numero
        self.nota = nota
        self.disciplina = disciplina

    def mostrar_dados(self):
        print(
            f"Aluno: {self.nome} | Número: {self.numero} | "
            f"Disciplina: {self.disciplina} | Nota: {self.nota}"
        )

    def __str__(self):
        return f"{self.nome} (n.º {self.numero}) - {self.disciplina}: {self.nota}"


# Tarefa 2: Classe Base para calcular a área de um retângulo
class Base:
    def __init__(self, comprimento, largura):
        self.comprimento = comprimento
        self.largura = largura

    def calcular_area(self):
        return self.comprimento * self.largura


def executar_tarefa_1():
    print("--- Tarefa 1: Dados do aluno ---")
    nome = input("Introduz o nome do aluno: ")
    numero = input("Introduz o número do aluno: ")
    disciplina = input("Introduz a disciplina: ")

    while True:
        try:
            nota = float(input("Introduz a nota (0 a 20): "))
            if 0 <= nota <= 20:
                break
            print("Erro: a nota deve estar entre 0 e 20.")
        except ValueError:
            print("Erro: introduz um valor numérico válido.")

    estudante = aluno(nome, numero, nota, disciplina)
    estudante.mostrar_dados()


def executar_tarefa_2():
    print("\n--- Tarefa 2: Área do retângulo ---")
    while True:
        try:
            comprimento = float(input("Introduz o comprimento: "))
            largura = float(input("Introduz a largura: "))
            if comprimento > 0 and largura > 0:
                break
            print("Erro: o comprimento e a largura devem ser maiores que zero.")
        except ValueError:
            print("Erro: introduz valores numéricos válidos.")

    retangulo = Base(comprimento, largura)
    area = retangulo.calcular_area()
    print(f"A área do retângulo é: {area}")


if __name__ == "__main__":
    executar_tarefa_1()
    executar_tarefa_2()