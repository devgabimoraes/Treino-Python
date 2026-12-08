# 035 Desenvolva um programa que leia o comprimento de 3 retas e diga ao usuário se elas podem ou não formar um triângulo
ladoa= int(input("Digite 1 lado: "))
ladob= int(input("Digite 2 lado: "))
ladoc= int(input("Digite 3 lado: "))
if ladoa + ladob < ladoc:
    print("NÃO FORMA TRIÂNGULO")
elif ladoa + ladoc < ladob:
    print("NÃO FORMA TRIÂNGULO")
elif ladob + ladoc < ladoa:
    print("NÃO FORMA TRIÂNGULO")
else:
    print("FORMA TRIÂNGULO")