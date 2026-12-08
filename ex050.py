#050 « 6min

soma=0;
print("Digite 6 números!");
for i in range(1, 7):
    num=int(input("Digite o {} número".format(i)));
    if num%2==0:
        soma += num;
print(soma);