#053

frase = str(input("Digite uma frase: ")).strip().upper()
palavra = frase.split()
junto = ''.join(palavra)
inverso = ''
print(junto)

for i in range(len(junto) - 1, -1, -1):
    inverso += junto[i]
print(junto, inverso)
if junto == inverso:
    print("Isto é um PALÍNDROMO")
else:
    print("Isto NÃO é um PALÍNDROMO")