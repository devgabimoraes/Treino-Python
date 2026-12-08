sexo = ''
while sexo != 'M' and sexo != 'F':
    sexo = input("Digite seu sexo [M/F]: ")
    if sexo != 'M' and sexo != 'F':
        print("Valor inválido!")
print("Sexo {} escolhido.".format(sexo))