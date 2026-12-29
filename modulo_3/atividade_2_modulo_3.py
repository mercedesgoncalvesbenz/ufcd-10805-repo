# 1. Lista de notas
notas = [14, 16, 12, 18, 15]
primeiro = notas[0]
ultimo = notas[-1]
notas.append(17)
notas.remove(12)
media = sum(notas) / len(notas)

print(f"Primeira nota: {primeiro}, Ultima nota: {ultimo}")
print(f"Lista final: {notas} | Media: {media:.2f}")

# 2. Tuplo numa linha
vetor = (1, 4, 7, 12, 9, 2, 5, 16, 99, 2)
for numero in vetor:
    print(numero, end=" ")
print()

# 3. Meses com 30 dias
meses = (
    "Janeiro", "Fevereiro", "Marco", "Abril", "Maio", "Junho",
    "Julho", "Agosto", "Setembro", "Outubro", "Novembro", "Dezembro"
)
meses_30 = ("Abril", "Junho", "Setembro", "Novembro")
selecionados = [m for m in meses if m in meses_30]
print("Os meses que têm 30 dias são: " + ", ".join(selecionados) + ".")
