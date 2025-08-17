idade = int(input("Digite a sua idade: "))
cidadania = input("Você é brasileiro? (sim/não) ").lower()

if idade >= 16 and cidadania == "sim":
    print("Você pode votar.")
elif idade < 16 and cidadania == "sim":
    print("Você não pode votar.")
elif  cidadania == "não":
    print("Apenas brasileiros podem votar.")
else:
    print("informações invalidas")

    