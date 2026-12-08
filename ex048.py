#048 « 4min
soma = 0;
print("Soma: ");
for i in range(1, 501, 2):
    if i%3==0:
        soma += i;
print(soma);