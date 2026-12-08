#058
from random import randint

sorteio = randint(0, 10)
palpite = 0
contador = 0

while palpite != sorteio:
    palpite=int(input("Digite um palpite (0 a 10):"))
    contador +=1
    print("Resposta errada! Tente novamente!")
print("ACERTOUUU!")
print("Foram {} tentativas!".format(contador))