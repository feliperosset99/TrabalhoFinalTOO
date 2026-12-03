# main.py: programa principal. Atende o cliente pelo terminal: pede os dados, mostra os mecânicos, recebe a recomendação, escolhe o conserto, decide sobre o orçamento e avalia o atendimento.

import time

from model.enums import TipoVeiculo
from model.excecoes import DadoInvalidoError
from model.fabrica import FabricaDeVeiculos
from model.oficina import Oficina
from model.pessoa import Cliente, Mecanico

oficina = Oficina("Mecânica ST")
fabrica = FabricaDeVeiculos()

oficina.cadastrar_mecanico(Mecanico("Carlos Mendes", "111.222.333-44", 3200, "Motor e injeção"))
oficina.cadastrar_mecanico(Mecanico("Diego Rocha", "555.666.777-88", 2900, "Suspensão e freios"))
oficina.cadastrar_mecanico(Mecanico("Rafael Costa", "999.888.777-66", 3000, "Elétrica e ar-condicionado"))
oficina.cadastrar_mecanico(Mecanico("Marcelo Pires", "444.333.222-11", 3100, "Câmbio e embreagem"))

print()
print("=" * 50)
print(" MECÂNICA ST")
print("=" * 50)
print("Informe seus dados para o atendimento.")

while True:
    print()
    nome = input("Seu nome: ")
    modelo = input("Qual é o seu carro? ")
    placa = input("Placa: ")
    ano_texto = input("Ano: ")
    cpf = input("Seu CPF: ")
    try:
        ano = int(ano_texto)
        cliente = Cliente(nome, cpf)
        carro = fabrica.criar(TipoVeiculo.CARRO, placa, modelo, ano, 4)
        break
    except DadoInvalidoError as erro:
        print("Erro:", erro)
    except ValueError:
        print("Erro: o ano deve ser um número.")
    print("Vamos tentar de novo.")

oficina.cadastrar_cliente(cliente)
cliente.adicionar_veiculo(carro)

print()
print("-" * 50)
print(" NOSSOS MECÂNICOS")
print("-" * 50)
mecanicos = oficina.mecanicos
for posicao in range(len(mecanicos)):
    print(f" {posicao + 1} - {mecanicos[posicao].nome} ({mecanicos[posicao].especialidade})")

print()
while True:
    escolha = input("Digite o número do mecânico: ")
    if escolha.isdigit() and int(escolha) >= 1 and int(escolha) <= len(mecanicos):
        mecanico = mecanicos[int(escolha) - 1]
        break
    print("Opção inválida.")

recomendado = oficina.recomendar_conserto(mecanico)
print()
print(f"{mecanico.nome} analisou o seu {carro.modelo} e recomenda: {recomendado.descricao}.")

print()
print("-" * 50)
print(" CONSERTOS DISPONÍVEIS")
print("-" * 50)
consertos = oficina.consertos
for posicao in range(len(consertos)):
    marca = ""
    if consertos[posicao] is recomendado:
        marca = "  <- recomendado"
    print(f" {posicao + 1:>2} - {consertos[posicao]}{marca}")

print()
while True:
    escolha = input("Digite o número do conserto que você quer fazer: ")
    if escolha.isdigit() and int(escolha) >= 1 and int(escolha) <= len(consertos):
        conserto = consertos[int(escolha) - 1]
        break
    print("Opção inválida.")

ordem = oficina.abrir_ordem(carro, mecanico)
ordem.adicionar_servico(conserto.descricao, conserto.valor)
orcamento = f"{ordem.valor_total():.2f}".replace(".", ",")

print()
print("-" * 50)
print(" ATENDIMENTO REGISTRADO")
print("-" * 50)
print(f" {'Cliente':<16}: {cliente.nome}")
print(f" {'Veículo':<16}: {carro}")
print(f" {'Atendido por':<16}: {mecanico.nome} ({mecanico.especialidade})")
print(f" {'Número da ordem':<16}: {ordem.numero}")
print(f" {'Situação atual':<16}: {ordem.situacao.value}")
print(f" {'Conserto':<16}: {conserto.descricao}")
print(f" {'Orçamento':<16}: R$ {orcamento}")
print()

resposta = ""
while resposta != "s" and resposta != "n":
    resposta = input("Você aceita o orçamento? (s/n): ").strip().lower()

if resposta == "n":
    ordem.cancelar()
    print()
    print(f"Orçamento recusado. A ordem {ordem.numero} está {ordem.situacao.value}.")
    print("Obrigado pela visita!")
else:
    ordem.iniciar_reparo()
    print()
    print(f"Orçamento aceito! A ordem {ordem.numero} está {ordem.situacao.value}.")
    print("Consertando seu carro", end="")
    for segundo in range(4):
        time.sleep(1)
        print(".", end="", flush=True)
    print()
    ordem.finalizar()
    print()
    print("Carro Pronto....")
    print()

    while True:
        numero_texto = input("Digite o número da sua ordem: ")
        try:
            numero = int(numero_texto)
        except ValueError:
            print("Digite apenas números.")
            continue
        ordem_buscada = oficina.buscar_ordem(numero)
        if ordem_buscada is None:
            print("Ordem não encontrada.")
        else:
            break

    print()
    print("=" * 50)
    print(" CONSERTO FINALIZADO!")
    print("=" * 50)
    print(f" {'Número da ordem':<16}: {ordem_buscada.numero}")
    print(f" {'Situação':<16}: {ordem_buscada.situacao.value}")
    print(f" {'Atendido por':<16}: {ordem_buscada.mecanico.nome}")
    print(f" {'Conserto':<16}: {conserto.descricao}")
    print()

    while True:
        nota_texto = input("Deixe sua avaliação de 1 a 5 estrelas: ")
        try:
            ordem_buscada.avaliar(int(nota_texto))
            break
        except DadoInvalidoError as erro:
            print("Erro:", erro)
        except ValueError:
            print("Erro: digite um número de 1 a 5.")

    print()
    print("Sua avaliação:", "★" * ordem_buscada.avaliacao)
    if ordem_buscada.avaliacao <= 3:
        print("Tomara que seu carro estrague")
    else:
        print("Obrigado! Você é o melhor cliente que essa mecânica já teve!")
