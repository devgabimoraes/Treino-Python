#056

soma = 0
nomeVelho = ''
idadeVelho = 0
achouHomem = False
qtdMulherNova = 0
for i in range (4):
    nome=input("Digite o nome da {} pessoa: ".format(i + 1)).strip()
    idade = int(input("Digite a idade da {} pessoa: ".format(i + 1)))
    sexo = input("Digite o sexo (M/F): ").upper().strip()
    soma += idade
    
    if sexo == 'M':
        if not achouHomem:
            idadeVelho = idade
            nomeVelho = nome
            achouHomem = True
        elif idade > idadeVelho:
            idadeVelho = idade
            nomeVelho = nome
    if sexo == 'F' and idade < 20:
        qtdMulherNova += 1
        
media = soma / 4
print("Média idade: {} anos \n".format(media))
print("Nome homem mais velho: {} \n".format(nomeVelho))
print("Qtd mulheres com menos de 20 anos: {} \n".format(qtdMulherNova))