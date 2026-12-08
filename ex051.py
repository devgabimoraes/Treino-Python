#051

nro = int(input("Qual o primeiro termo da PA: "))
razao = int(input("Qual a razão da PA: "))
decimo = nro + (10-1) * razao

for i in range(nro, decimo + razao, razao):
    print("{} ".format(i), end= " »")
print("ACABOU!")