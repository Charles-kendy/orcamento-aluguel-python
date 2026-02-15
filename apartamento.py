from imovel import Imovel

class Apartamento(Imovel):
    def __init__(self, quartos, garagem, tem_criancas):
        super().__init__(700)
        self.quartos = quartos
        self.garagem = garagem
        self.tem_criancas = tem_criancas

    def calcular_aluguel(self):
        if self.quartos == 2:
            self.valor_final += 200

        if self.garagem:
            self.valor_final += 300

        if not self.tem_criancas:
            self.valor_final *= 0.95

        return self.valor_final
