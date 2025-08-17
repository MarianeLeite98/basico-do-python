class Estudante:
    def __init__(self, nome):
        self.nome = nome
        self.notas = []  # Inicializa uma lista vazia para armazenar as notas

    def adicionar_nota(self, nota):
        self.notas.append(nota)

    def calcular_media(self):
        return sum(self.notas) / len(self.notas) if self.notas else 0

# Criar uma instância da classe Estudante
estudante = Estudante("Renata")
estudante.adicionar_nota(85)
estudante.adicionar_nota(92)
estudante.adicionar_nota(77)

print(f"Média de {estudante.nome}: {estudante.calcular_media():.2f}")