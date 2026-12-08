nome = input("Digite seu nome: ")
nota1 = float(input("Digite a primeira nota: "))
nota2 = float(input("Digite a segunda nota: "))
media = (nota1 + nota2) / 2
if media <5:
    print("Média {:.2f}. Reprovado".format(media))
elif media < 6.9:
    print("Média {:.2f}. Recuperação".format(media))
else:
    print("Média {:.2f}. Aprovado".format(media))