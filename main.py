from apartamento import Apartamento
from casa import Casa
from estudio import Estudio
import csv

print("Bem-vindo à Imobiliária R.M")
print("Escolha o tipo de imóvel:")
print("1 - Apartamento")
print("2 - Casa")
print("3 - Estúdio")

opcao = input("Digite a opção desejada: ")

if opcao == "1":
    quartos = int(input("Quantidade de quartos (1 ou 2): "))
    garagem = input("Possui garagem? (s/n): ").lower() == "s"
    criancas = input("Possui crianças? (s/n): ").lower() == "s"

    imovel = Apartamento(quartos, garagem, criancas)

elif opcao == "2":
    quartos = int(input("Quantidade de quartos (1 ou 2): "))
    garagem = input("Possui garagem? (s/n): ").lower() == "s"

    imovel = Casa(quartos, garagem)

elif opcao == "3":
    vagas = int(input("Quantidade de vagas de estacionamento: "))

    imovel = Estudio(vagas)

else:
    print("Opção inválida!")
    exit()

valor_aluguel = imovel.calcular_aluguel()

print(f"\nValor do aluguel mensal: R$ {valor_aluguel:.2f}")

valor_contrato = 2000
parcelas = int(input("Em quantas vezes deseja parcelar o contrato (até 5)? "))

if parcelas > 5:
    parcelas = 5

valor_parcela = valor_contrato / parcelas

print(f"Valor do contrato: R$ {valor_contrato:.2f}")
print(f"{parcelas}x de R$ {valor_parcela:.2f}")

with open("orcamento.csv", "w", newline="") as arquivo:
    escritor = csv.writer(arquivo)
    escritor.writerow(["Parcela", "Valor"])

    for i in range(1, 13):
        escritor.writerow([i, f"{valor_aluguel:.2f}"])

print("\nArquivo orcamento.csv gerado com sucesso!")
