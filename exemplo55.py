class Produto:
    def __init__(self, nome, preco, quantidade):
        self.nome = nome
        self.preco = preco
        self.quantidade = quantidade

    def valor_total(self):
        return self.preco * self.quantidade

class Inventario:
    def __init__(self):
        self.produtos = []

    def adicionar_produto(self, produto):
        self.produtos.append(produto)

    def valor_total_inventario(self):
        return sum(produto.valor_total() for produto in self.produtos)

# Criar instâncias da classe Produto
produto1 = Produto("Laptop", 3000, 5)
produto2 = Produto("mouse", 50, 20)
inventario = Inventario()
inventario.adicionar_produto(produto1)
inventario.adicionar_produto(produto2)
print(f"Valor total do inventário: {inventario.valor_total_inventario():.2f}")
