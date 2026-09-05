# Orçamento de Aluguel de Imóveis em Python

Projeto acadêmico desenvolvido em Python para simular o cálculo de aluguel de diferentes tipos de imóveis e gerar um arquivo CSV com os valores calculados.

## 1. Descrição do Projeto

O projeto consiste em uma aplicação de linha de comando para realizar uma simulação de orçamento de aluguel.

O usuário escolhe entre apartamento, casa ou estúdio e informa as características solicitadas. A partir dessas informações, o sistema calcula o valor mensal do aluguel de acordo com as regras definidas para cada tipo de imóvel.

Ao final da execução, o sistema também gera um arquivo `orcamento.csv` com os valores calculados.

## 2. Objetivo

O objetivo do projeto é aplicar conceitos de programação em Python, principalmente Programação Orientada a Objetos, organização de classes e manipulação de arquivos CSV.

Durante o desenvolvimento foram trabalhados conceitos como:

- Classes e objetos;
- Herança;
- Sobrescrita de métodos;
- Estrutura condicional;
- Entrada de dados pelo usuário;
- Manipulação de arquivos CSV;
- Organização do código em diferentes módulos.

## 3. Estrutura do Projeto

O projeto está organizado nos seguintes arquivos:

- `main.py` – responsável pela interação com o usuário, escolha do imóvel, cálculo do orçamento e geração do arquivo CSV;
- `imovel.py` – classe base utilizada pelos diferentes tipos de imóveis;
- `apartamento.py` – implementação das regras de cálculo para apartamentos;
- `casa.py` – implementação das regras de cálculo para casas;
- `estudio.py` – implementação das regras de cálculo para estúdios;
- `orcamento.csv` – arquivo gerado pelo programa para armazenar os valores calculados.

## 4. Tipos de Imóveis

### Apartamento

O apartamento possui valor-base de R$ 700.

O cálculo considera:

- Acréscimo de R$ 200 para apartamentos com 2 quartos;
- Acréscimo de R$ 300 quando possui garagem;
- Redução de 5% quando não possui crianças.

### Casa

A casa possui valor-base de R$ 900.

O cálculo considera:

- Acréscimo de R$ 250 para casas com 2 quartos;
- Acréscimo de R$ 300 quando possui garagem.

### Estúdio

O estúdio possui valor-base de R$ 1.200.

O cálculo considera:

- Acréscimo de R$ 250 quando possui 2 ou mais vagas de estacionamento;
- Acréscimo de R$ 60 para cada vaga adicional acima de 2.

## 5. Funcionamento

Ao iniciar o programa, o usuário escolhe o tipo de imóvel:

1. Apartamento
2. Casa
3. Estúdio

Depois, o sistema solicita as informações necessárias para realizar o cálculo.

Após calcular o aluguel mensal, o programa apresenta o valor na tela e também permite definir a quantidade de parcelas do contrato, limitada a 5 parcelas.

O sistema então gera o arquivo `orcamento.csv` com os valores correspondentes ao aluguel calculado.

## 6. Arquivo CSV

O arquivo `orcamento.csv` é criado automaticamente pelo programa.

Ele possui as colunas:

- `Parcela`
- `Valor`

O arquivo é utilizado para registrar os valores calculados pelo sistema, facilitando a visualização do orçamento gerado.

## 7. Tecnologias Utilizadas

- Python
- Programação Orientada a Objetos (POO)
- Módulo `csv`

## 8. Como Executar

É necessário ter o Python instalado no computador.

Clone o repositório:

`git clone https://github.com/Charles-kendy/orcamento-aluguel-python.git`

Acesse a pasta:

`cd orcamento-aluguel-python`

Execute o programa:

`python main.py`

Após a execução, o arquivo `orcamento.csv` será gerado ou atualizado pelo sistema.

## 9. Objetivo Acadêmico

Este projeto foi desenvolvido para fins acadêmicos, com o objetivo de praticar conceitos de programação em Python, Programação Orientada a Objetos, herança, organização de módulos e manipulação de arquivos CSV.

## 10. Autor

Charles Kendy Tanaka
