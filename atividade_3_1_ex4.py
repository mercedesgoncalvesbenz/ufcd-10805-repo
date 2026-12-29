# Leitura da temperatura usando float para aceitar valores decimais
temperatura = float(input("Qual a temperatura da água (graus C)? "))

# Determinação do estado físico da água
if temperatura <= 0:
    print("A água está no estado sólido.")
elif temperatura < 100:
    print("A água está no estado líquido.")
else:
    print("A água está no estado gasoso.")