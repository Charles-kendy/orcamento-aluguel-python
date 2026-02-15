from imovel import Imovel

class Casa(Imovel):
    def __init__(self, quartos, garagem):
        super().__init__(900)
        self.quartos = quartos
        self.garagem = garagem

    def calcular_aluguel(self):
        if self.quartos == 2:
            self.valor_final += 250

        if self.garagem:
            self.valor_final += 300

        return self.valor_final
