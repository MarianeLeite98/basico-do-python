mensagem = "FATEC"         # Define a string original
invertida = ""             # Cria uma string vazia para armazenar o resultado

for caractere in mensagem: # Percorre cada letra da string original
    invertida = caractere + invertida  # Adiciona o caractere no início da nova string
print("String invertida:", invertida)  # Exibe a string invertida