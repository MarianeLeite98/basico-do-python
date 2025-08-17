#frase ou palavra que se pode ler 
#da esquerda pra direita ou vice-versa
def palindromo(palavra):
    palavra= palavra.lower().replace(" ", "")
    return palavra == palavra[::-1]

resultado = palindromo("Apos a sopa")
print(f"A frase é um palíndromo? {resultado}")