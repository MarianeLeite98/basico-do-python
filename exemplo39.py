# Jogo de adivinhação
import random
numero_secreto = random.randint(1, 100)  # Gera um número aleatório entre 1 e 100
tentativa = None  # Inicializa a variável de tentativa
while tentativa != numero_secreto:  # Continua até acertar o número
    tentativa = int(input("adivinhe o numero entre 1 e 100: "))
    if tentativa < numero_secreto:
        print("Muito baixo! Tente novamente.")
    elif tentativa > numero_secreto:
        print("Muito alto! Tente novamente.")   
print("Parabéns! Você acertou o número:", numero_secreto)  # Mensagem de sucesso
