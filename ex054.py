#054

from datetime import datetime

maiores = 0
menores = 0
anoAtual = datetime.now().year
idade = 0

print("Digite o ano do seu nascimento: ")
for i in range (0, 7):
    ano= int(input("Pessoa {} ".format(i + 1)))
    idade = anoAtual-ano
    if idade >= 18:
        maiores += 1
    else:
        menores += 1
print("Maiores de 18: {} | Menores de 18: {}".format(maiores, menores))