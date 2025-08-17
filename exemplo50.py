#contruindo uma classe pessoas
class Pessoas:
    def __init__(self, nome, idade, UF):
        self.nome = nome
        self.idade = idade
        self.UF = UF

#atributos
P1 = Pessoas("gislene", 47, "Rio Grande do Sul")

#imprimindo
print("Nome:", P1.nome)
print("Idade:", P1.idade)
print("UF:", P1.UF)