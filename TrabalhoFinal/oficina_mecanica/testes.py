# testes.py: testes práticos do sistema. Mostra OK ou FALHOU para cada teste. Execute com: python testes.py

from model.conserto import Conserto
from model.enums import SituacaoOrdem, TipoVeiculo
from model.excecoes import DadoInvalidoError, TransicaoInvalidaError
from model.fabrica import FabricaDeVeiculos
from model.oficina import Oficina
from model.orcamentos import OrcamentoPromocional, OrcamentoUrgente
from model.pessoa import Cliente, Funcionario, Mecanico, Pessoa
from model.servico import Servico
from model.veiculo import Caminhonete, Carro, Moto, Veiculo

fabrica = FabricaDeVeiculos()
falhas = 0


print()
print("--- Classes que não podem ser instanciadas ---")

try:
    Pessoa("Ana", "12345678909")
    recusou = False
except TypeError:
    recusou = True
if recusou:
    print("OK  Pessoa não pode ser instanciada")
else:
    print("FALHOU  Pessoa não deveria poder ser instanciada")
    falhas = falhas + 1

try:
    Funcionario("Beto", "12345678909", 1000)
    recusou = False
except TypeError:
    recusou = True
if recusou:
    print("OK  Funcionario não pode ser instanciada")
else:
    print("FALHOU  Funcionario não deveria poder ser instanciada")
    falhas = falhas + 1

try:
    Veiculo("ABC1234", "Gol", 2020)
    recusou = False
except TypeError:
    recusou = True
if recusou:
    print("OK  Veiculo não pode ser instanciado")
else:
    print("FALHOU  Veiculo não deveria poder ser instanciado")
    falhas = falhas + 1


print()
print("--- Validação dos dados (atributos protegidos) ---")

carro = Carro("abc-1d23", "Civic", 2020, 4)
if carro.placa == "ABC1D23":
    print("OK  Placa é convertida para maiúsculas e sem hífen")
else:
    print("FALHOU  Placa deveria ser padronizada")
    falhas = falhas + 1

try:
    Carro("123", "Civic", 2020, 4)
    recusou = False
except DadoInvalidoError:
    recusou = True
if recusou:
    print("OK  Placa inválida é recusada")
else:
    print("FALHOU  Placa inválida foi aceita")
    falhas = falhas + 1

try:
    Carro("ABC1234", "Civic", 1800, 4)
    recusou = False
except DadoInvalidoError:
    recusou = True
if recusou:
    print("OK  Ano inválido é recusado")
else:
    print("FALHOU  Ano inválido foi aceito")
    falhas = falhas + 1

try:
    Carro("ABC1234", "Ford Model T", 1939, 2)
    recusou = False
except DadoInvalidoError:
    recusou = True
if recusou:
    print("OK  Carro de 1939 (abaixo de 1940) é recusado")
else:
    print("FALHOU  Carro de 1939 não deveria ser aceito")
    falhas = falhas + 1

carro_antigo = Carro("ABC1234", "Ford Coupé", 1940, 2)
if carro_antigo.ano == 1940:
    print("OK  Carro de 1940 é aceito")
else:
    print("FALHOU  Carro de 1940 deveria ser aceito")
    falhas = falhas + 1

try:
    Cliente("Ana", "123")
    recusou = False
except DadoInvalidoError:
    recusou = True
if recusou:
    print("OK  CPF inválido é recusado")
else:
    print("FALHOU  CPF inválido foi aceito")
    falhas = falhas + 1

try:
    Mecanico("Beto", "12345678901", -10, "Geral")
    recusou = False
except DadoInvalidoError:
    recusou = True
if recusou:
    print("OK  Salário negativo é recusado")
else:
    print("FALHOU  Salário negativo foi aceito")
    falhas = falhas + 1

try:
    Servico("Teste", 0)
    recusou = False
except DadoInvalidoError:
    recusou = True
if recusou:
    print("OK  Serviço com valor zero é recusado")
else:
    print("FALHOU  Serviço com valor zero foi aceito")
    falhas = falhas + 1

if hasattr(carro, "_Veiculo__placa") and not hasattr(carro, "__placa"):
    print("OK  Atributo privado fica escondido (name mangling)")
else:
    print("FALHOU  O atributo privado deveria ter o nome alterado")
    falhas = falhas + 1

cliente_teste = Cliente("Ana", "12345678909")
cliente_teste.adicionar_veiculo(carro)
if isinstance(cliente_teste.veiculos, tuple):
    print("OK  Lista de veículos do cliente não pode ser alterada por fora")
else:
    print("FALHOU  A lista de veículos deveria ser uma tupla")
    falhas = falhas + 1


print()
print("--- Herança e polimorfismo ---")

hilux = Caminhonete("HIL4X55", "Hilux", 2019, 4, 1000)
mecanico = Mecanico("Carlos", "11122233344", 3000, "Motor e injeção")
if isinstance(hilux, Carro) and isinstance(hilux, Veiculo):
    print("OK  Caminhonete é um Carro e é um Veiculo")
else:
    print("FALHOU  Hierarquia de veículos incorreta")
    falhas = falhas + 1

if isinstance(mecanico, Funcionario) and isinstance(mecanico, Pessoa):
    print("OK  Mecanico é um Funcionario e é uma Pessoa")
else:
    print("FALHOU  Hierarquia de pessoas incorreta")
    falhas = falhas + 1

moto = Moto("ABC1235", "CG", 2020, 160)
if carro.fator_complexidade() == 1.0 and moto.fator_complexidade() == 0.8 and hilux.fator_complexidade() == 1.4:
    print("OK  Cada veículo tem o seu fator de complexidade (override)")
else:
    print("FALHOU  Fatores de complexidade incorretos")
    falhas = falhas + 1

if "160cc" in moto.descrever() and "Moto" in moto.descrever():
    print("OK  Descrição reaproveita a da classe pai e acrescenta detalhes (super)")
else:
    print("FALHOU  Descrição da moto incorreta")
    falhas = falhas + 1

if mecanico.calcular_comissao(1000) == 50.0:
    print("OK  Mecânico calcula 5% de comissão")
else:
    print("FALHOU  Comissão incorreta")
    falhas = falhas + 1

if Carro("ABC1234", "X", 2020, 4) == Carro("abc1234", "Y", 2021, 2):
    print("OK  Veículos com a mesma placa são iguais (__eq__)")
else:
    print("FALHOU  Veículos com a mesma placa deveriam ser iguais")
    falhas = falhas + 1

if Cliente("A", "12345678909") == Cliente("B", "123.456.789-09"):
    print("OK  Pessoas com o mesmo CPF são iguais (__eq__)")
else:
    print("FALHOU  Pessoas com o mesmo CPF deveriam ser iguais")
    falhas = falhas + 1

oficina_busca = Oficina("Teste")
oficina_busca.cadastrar_cliente(cliente_teste)
if oficina_busca.buscar_veiculos("abc-1d23") == [carro] and oficina_busca.buscar_veiculos(cliente_teste) == [carro]:
    print("OK  buscar_veiculos funciona com placa (texto) e com Cliente")
else:
    print("FALHOU  Busca de veículos incorreta")
    falhas = falhas + 1

try:
    oficina_busca.buscar_veiculos(42)
    recusou = False
except TypeError:
    recusou = True
if recusou:
    print("OK  buscar_veiculos recusa outros tipos de argumento")
else:
    print("FALHOU  A busca por número deveria ser recusada")
    falhas = falhas + 1


print()
print("--- Fábrica de veículos ---")

if (isinstance(fabrica.criar(TipoVeiculo.CARRO, "ABC1234", "Gol", 2020, 4), Carro)
        and isinstance(fabrica.criar(TipoVeiculo.MOTO, "ABC1234", "CG", 2020, 160), Moto)
        and isinstance(fabrica.criar(TipoVeiculo.CAMINHONETE, "ABC1234", "Hilux", 2020, 1000), Caminhonete)):
    print("OK  A fábrica cria o objeto do tipo pedido")
else:
    print("FALHOU  A fábrica criou o tipo errado")
    falhas = falhas + 1

try:
    fabrica.criar("aviao", "ABC1234", "X", 2020, 1)
    recusou = False
except ValueError:
    recusou = True
if recusou:
    print("OK  A fábrica recusa tipo desconhecido")
else:
    print("FALHOU  A fábrica deveria recusar tipo desconhecido")
    falhas = falhas + 1


print()
print("--- Estados da ordem de serviço ---")

oficina = Oficina("Teste")
ordem = oficina.abrir_ordem(carro, mecanico)
ordem.adicionar_servico("Troca de óleo e filtro", 250.0)
ordem.iniciar_reparo()
ordem.aguardar_peca()
ordem.retomar_reparo()
ordem.finalizar()
esperado = (SituacaoOrdem.ABERTA, SituacaoOrdem.EM_REPARO, SituacaoOrdem.AGUARDANDO_PECA,
            SituacaoOrdem.EM_REPARO, SituacaoOrdem.FINALIZADA)
if ordem.historico == esperado:
    print("OK  A ordem percorre todos os estados e o histórico registra cada um")
else:
    print("FALHOU  Histórico da ordem incorreto")
    falhas = falhas + 1

ordem_vazia = oficina.abrir_ordem(carro, mecanico)
try:
    ordem_vazia.iniciar_reparo()
    recusou = False
except TransicaoInvalidaError:
    recusou = True
if recusou:
    print("OK  Não inicia reparo sem serviços")
else:
    print("FALHOU  Não deveria iniciar reparo sem serviços")
    falhas = falhas + 1

try:
    ordem_vazia.finalizar()
    recusou = False
except TransicaoInvalidaError:
    recusou = True
if recusou and ordem_vazia.situacao == SituacaoOrdem.ABERTA:
    print("OK  Não finaliza ordem que ainda está aberta")
else:
    print("FALHOU  Não deveria finalizar ordem aberta")
    falhas = falhas + 1

ordem_vazia.cancelar()
try:
    ordem_vazia.cancelar()
    recusou = False
except TransicaoInvalidaError:
    recusou = True
if recusou:
    print("OK  Ordem cancelada não aceita mais ações")
else:
    print("FALHOU  Ordem cancelada não deveria aceitar ações")
    falhas = falhas + 1

try:
    ordem_vazia.adicionar_servico("Freios", 280.0)
    recusou = False
except TransicaoInvalidaError:
    recusou = True
if recusou:
    print("OK  Ordem cancelada não aceita mais serviços")
else:
    print("FALHOU  Ordem cancelada não deveria aceitar serviços")
    falhas = falhas + 1


print()
print("--- Formas de orçamento ---")

ordem_orcamento = oficina.abrir_ordem(carro, mecanico)
ordem_orcamento.adicionar_servico("Revisão geral", 350.0)
valor_padrao = ordem_orcamento.valor_total()
ordem_orcamento.orcamento = OrcamentoPromocional(0.10)
valor_promocional = ordem_orcamento.valor_total()
ordem_orcamento.orcamento = OrcamentoUrgente()
valor_urgente = ordem_orcamento.valor_total()
if valor_padrao == 350.0 and valor_promocional == 315.0 and valor_urgente == 437.5:
    print("OK  O mesmo serviço gera valores diferentes conforme a forma de orçamento")
else:
    print("FALHOU  Valores de orçamento incorretos:", valor_padrao, valor_promocional, valor_urgente)
    falhas = falhas + 1

ordem_moto = oficina.abrir_ordem(moto, mecanico)
ordem_moto.adicionar_servico("Revisão geral", 350.0)
if ordem_moto.valor_total() == 280.0:
    print("OK  O fator do veículo entra no cálculo do orçamento")
else:
    print("FALHOU  A moto deveria custar 350 x 0,8")
    falhas = falhas + 1


print()
print("--- Relacionamentos entre classes ---")

oficina2 = Oficina("Teste 2")
carro2 = Carro("DEF5678", "Gol", 2018, 4)
ordem2 = oficina2.abrir_ordem(carro2, mecanico)
del ordem2
if carro2.placa == "DEF5678":
    print("OK  Apagar a ordem não apaga o veículo (existe de forma independente)")
else:
    print("FALHOU  O veículo deveria continuar existindo")
    falhas = falhas + 1

ordem3 = oficina2.abrir_ordem(carro2, mecanico)
ordem3.adicionar_servico("Freios", 280.0)
if len(ordem3) == 1 and "Freios" in ordem3:
    print("OK  Os serviços são criados dentro da ordem")
else:
    print("FALHOU  O serviço deveria estar dentro da ordem")
    falhas = falhas + 1

oficina3 = Oficina("Teste 3")
ordem_a = oficina3.abrir_ordem(carro2, mecanico)
ordem_a.adicionar_servico("Troca de óleo e filtro", 250.0)
ordem_a.iniciar_reparo()
ordem_a.finalizar()
ordem_b = oficina3.abrir_ordem(carro2, mecanico)
ordem_b.adicionar_servico("Freios", 280.0)
if oficina3.faturamento() == 250.0 and ordem_a.comissao_mecanico() == 12.5 and ordem_b.comissao_mecanico() == 0.0:
    print("OK  Faturamento e comissão só consideram ordens finalizadas")
else:
    print("FALHOU  Faturamento ou comissão incorretos")
    falhas = falhas + 1


print()
print("--- Atendimento: mecânicos, recomendação e consertos ---")

oficina_atendimento = Oficina("Teste 4")
especialidades = ["Motor e injeção", "Suspensão e freios", "Elétrica e ar-condicionado", "Câmbio e embreagem"]
todas_ok = True
for especialidade in especialidades:
    mecanico_esp = Mecanico("Teste", "11122233344", 1000, especialidade)
    recomendado = oficina_atendimento.recomendar_conserto(mecanico_esp)
    if recomendado.especialidade != especialidade:
        todas_ok = False
if todas_ok:
    print("OK  Cada mecânico recomenda um conserto da sua especialidade")
else:
    print("FALHOU  A recomendação deveria ser da especialidade do mecânico")
    falhas = falhas + 1

lista_motor = oficina_atendimento.consertos_do_mecanico(mecanico)
so_motor = len(lista_motor) > 0
for conserto_motor in lista_motor:
    if conserto_motor.especialidade != "Motor e injeção":
        so_motor = False
if so_motor:
    print("OK  consertos_do_mecanico devolve só consertos da especialidade dele")
else:
    print("FALHOU  A lista deveria ter só consertos de motor")
    falhas = falhas + 1

if len(oficina_atendimento.consertos) > 0 and str(Conserto("Teste", 250.0, "X")) == "Teste - R$ 250,00":
    print("OK  O catálogo tem consertos e o preço aparece em reais")
else:
    print("FALHOU  Catálogo ou formato do preço incorreto")
    falhas = falhas + 1

ordem_atendimento = oficina_atendimento.abrir_ordem(carro, mecanico)
if oficina_atendimento.buscar_ordem(ordem_atendimento.numero) is ordem_atendimento:
    print("OK  A ordem é encontrada pelo número")
else:
    print("FALHOU  A ordem deveria ser encontrada pelo número")
    falhas = falhas + 1

if oficina_atendimento.buscar_ordem(99999) is None:
    print("OK  Número de ordem inexistente não encontra nada")
else:
    print("FALHOU  Número inexistente deveria devolver None")
    falhas = falhas + 1

ordem_atendimento.cancelar()
if ordem_atendimento.situacao == SituacaoOrdem.CANCELADA:
    print("OK  Orçamento recusado cancela a ordem")
else:
    print("FALHOU  A ordem deveria estar cancelada")
    falhas = falhas + 1


print()
print("--- Avaliação do atendimento ---")

ordem_avaliada = oficina_atendimento.abrir_ordem(carro, mecanico)
ordem_avaliada.adicionar_servico("Troca de bateria", 600.0)
if ordem_avaliada.avaliacao is None:
    print("OK  A ordem começa sem avaliação")
else:
    print("FALHOU  A ordem deveria começar sem avaliação")
    falhas = falhas + 1

try:
    ordem_avaliada.avaliar(5)
    recusou = False
except TransicaoInvalidaError:
    recusou = True
if recusou:
    print("OK  Não é possível avaliar uma ordem que não foi finalizada")
else:
    print("FALHOU  Não deveria avaliar ordem não finalizada")
    falhas = falhas + 1

ordem_avaliada.iniciar_reparo()
ordem_avaliada.finalizar()
try:
    ordem_avaliada.avaliar(0)
    recusou = False
except DadoInvalidoError:
    recusou = True
if recusou:
    print("OK  Nota 0 é recusada")
else:
    print("FALHOU  Nota 0 não deveria ser aceita")
    falhas = falhas + 1

try:
    ordem_avaliada.avaliar(6)
    recusou = False
except DadoInvalidoError:
    recusou = True
if recusou:
    print("OK  Nota 6 é recusada")
else:
    print("FALHOU  Nota 6 não deveria ser aceita")
    falhas = falhas + 1

ordem_avaliada.avaliar(4)
if ordem_avaliada.avaliacao == 4:
    print("OK  Avaliação de 1 a 5 é guardada na ordem finalizada")
else:
    print("FALHOU  A avaliação deveria ser 4")
    falhas = falhas + 1


print()
if falhas == 0:
    print("Todos os testes passaram!")
else:
    print(f"{falhas} teste(s) falharam.")
print()
