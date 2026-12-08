# 031- Desenvolva um programa que pergunte a distância de uma viagem em km. Calcule o preço da passagem, 
# cobrando R$0.50 por km para viagens de até 200 km e R$0.45 para viagens longas
distancia = float(input("Digite a distancia: "))
valorPagar = 0;
if distancia <= 200:
    valorPagar = distancia * 0.50
    print("Em uma distância de {:.2f} km você pagará {:.2f} R$".format(distancia, valorPagar))
else:
    valorPagar = distancia * 0.45
    print("Em uma distância de {:.2f} km você pagará {:.2f} R$".format(distancia, valorPagar))
