# 033 Faça um programa que leia 3 nros e mostre qual é o maior e qual é o menor.
num1= int(input("Digite 1 nro: "))
num2= int(input("Digite 2 nro: "))
num3= int(input("Digite 3 nro: "))
maior = 0;
menor= 0;
if num1 > num2 and num1 > num3:
    maior = num1;
    if num2 > num3:
        menor = num3;
    else:
        menor = num2;
elif num2 > num1 and num2 > num3:
    maior = num2;
    if num1 > num3:
        menor = num3;
    else:
        menor = num1;
elif num3 > num2 and num3 > num1:
    maior = num3;
    if num2 > num1:
        menor = num1;
    else:
        menor = num2;
print("Os números são: {}, {} e {}". format(num1, num2, num3))
print("O maior é {} e o menor é {}". format(maior, menor))