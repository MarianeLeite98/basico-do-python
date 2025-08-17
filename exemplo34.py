#solicita ao usuário um número
numero = int(input("Digite um númeromaior que 10: "))
#decrementa o numero até o 0
while numero >= 0:
    print (f"numero: {numero}")
    numero -= 1 #decrementa o numero 1 em cada iteração
print("decremento encerrado")