from imovel import Imovel

class Estudio(Imovel):
    def __init__(self, vagas):
        super().__init__(1200)
        self.vagas = vagas

    def calcular_aluguel(self):
        if self.vagas >= 2:
            self.valor_final += 250

            if self.vagas > 2:
                vagas_extras = self.vagas - 2
                self.valor_final += vagas_extras * 60

        return self.valor_final
