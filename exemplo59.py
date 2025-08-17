def maior_numero(lista):
    maior = lista[0]
    for numero in lista:
        if numero > maior:
            maior = numero
    return maior

numeros = [10, 20, 60, 55, 15, 7, 90]
resultado = maior_numero(numeros)
print(f"o maior numero é: {resultado}")