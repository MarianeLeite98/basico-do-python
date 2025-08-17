
#este codigo imprime os 10 primeiros numeros da sequência de Fibonacci

n = 10          # Define quantos números da sequência serão gerados
a, b = 0, 1     # Inicializa os dois primeiros números da sequência
i = 0           # Inicializa o contador
while i < n:    # Executa o loop enquanto i for menor que n
    print(a)    # Imprime o número atual da sequência
    a, b = b, a + b  # Atualiza os valores de a e b para os próximos da sequência
    i += 1      # Incrementa o contador