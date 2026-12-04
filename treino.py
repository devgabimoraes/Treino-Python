soma = 0
nomeVelho = ''
idadeVelho = 0
qtdVelho = 0
qtdMulherNova = 1
for i in range (0, 3):
    nome=input("Digite o nome da {} pessoa: ".format(i + 1))
    idade = int(input("Digite a idade da {} pessoa: ".format(i + 1)))
    soma += idade
    sexo = input("Digite o sexo (M ou F): ").upper()
    if sexo == 'M':
        qtdVelho = 1
        if qtdVelho == 1
            idadeVelho = idade
            nomeVelho = nome
        else:
            if idade > idadeVelho
                idadeVelho = idade
                nomeVelho = nome
    else:
        if idade < 20:
            qtdMulherNova += i
media = soma / 4
print("Média idade: {} anos \n".format(media))
print("Nome homem mais velho: {} \n".format(nomeVelho))
print("Qtd mulheres com menos de 20 anos: {} \n".format(qtdMulherNova))