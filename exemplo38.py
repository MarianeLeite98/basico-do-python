#verifica se é numero primo
num = 29              # Número a ser testado
i = 2                 # Começa a verificação a partir do 2
is_prime = True       # Assume que o número é primo até provar o contrário

while i <= num // 2:  # Testa divisores até a metade do número
    if num % i == 0:  # Se for divisível por algum número além de 1 e ele mesmo...
        is_prime = False  # ...não é primo
        break             # Sai do loop
    i += 1           # Incrementa o divisor

# Exibe o resultado
if is_prime:
    print(num, "é um número primo")
else:
    print(num, "não é um número primo")