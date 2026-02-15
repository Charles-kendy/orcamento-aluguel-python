class Imovel:
    def __init__(self, valor_base):
        self.valor_base = valor_base
        self.valor_final = valor_base

    def calcular_aluguel(self):
        return self.valor_final
