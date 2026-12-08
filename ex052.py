#052

num1 = int(input("Digite um número: "));
primo = 0;
for i in range(1, num1 + 1):
    if num1%i == 0:
        primo+=1;
        print("\033[33m", end=' ')
    else:
        print("\033[31m", end=' ')
    print("{}".format(i), end=' ')
print("\n\33[mO {} é divisível por {} números. \n".format(num1, primo))
if primo == 2:
    print("Logo, ele é PRIMO!")
else:
    print("Logo, ele NÃO é PRIMO!")