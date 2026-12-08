#055

maiorPeso = 0
menorPeso = 0

for i in range (0, 5):
    peso = float(input("Digite o peso da {} pessoa (kg): ".format(i + 1)))
    if i == 0:
        maiorPeso = peso
        menorPeso = peso
    else:
        if peso > maiorPeso:
            maiorPeso = peso
        if peso < menorPeso:
            menorPeso = peso
print("Maior peso: {} | Menor peso: {}".format(maiorPeso, menorPeso))