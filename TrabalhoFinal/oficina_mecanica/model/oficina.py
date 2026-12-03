# oficina.py: a oficina, com mecânicos, clientes, ordens, catálogo de consertos e buscas.

import random
from functools import singledispatchmethod

from model.conserto import Conserto
from model.enums import SituacaoOrdem
from model.ordem_servico import OrdemServico
from model.pessoa import Cliente


class Oficina:
    def __init__(self, nome):
        self.nome = nome
        self.__clientes = []
        self.__mecanicos = []
        self.__ordens = []
        self.__consertos = [
            Conserto("Troca de óleo e filtro", 250.0, "Motor e injeção"),
            Conserto("Troca de velas e cabos", 350.0, "Motor e injeção"),
            Conserto("Troca da correia dentada", 950.0, "Motor e injeção"),
            Conserto("Alinhamento e balanceamento", 160.0, "Suspensão e freios"),
            Conserto("Troca de pastilhas de freio", 380.0, "Suspensão e freios"),
            Conserto("Troca dos amortecedores dianteiros", 1500.0, "Suspensão e freios"),
            Conserto("Troca de bateria", 600.0, "Elétrica e ar-condicionado"),
            Conserto("Higienização e gás do ar-condicionado", 380.0, "Elétrica e ar-condicionado"),
            Conserto("Troca do óleo do câmbio", 300.0, "Câmbio e embreagem"),
            Conserto("Troca do kit de embreagem", 2200.0, "Câmbio e embreagem"),
        ]

    @property
    def clientes(self):
        return tuple(self.__clientes)

    @property
    def mecanicos(self):
        return tuple(self.__mecanicos)

    @property
    def ordens(self):
        return tuple(self.__ordens)

    @property
    def consertos(self):
        return tuple(self.__consertos)

    def cadastrar_cliente(self, cliente):
        if cliente not in self.__clientes:
            self.__clientes.append(cliente)

    def cadastrar_mecanico(self, mecanico):
        if mecanico not in self.__mecanicos:
            self.__mecanicos.append(mecanico)

    def consertos_do_mecanico(self, mecanico):
        lista = []
        for conserto in self.__consertos:
            if conserto.especialidade == mecanico.especialidade:
                lista.append(conserto)
        return lista

    def recomendar_conserto(self, mecanico):
        return random.choice(self.consertos_do_mecanico(mecanico))

    def abrir_ordem(self, veiculo, mecanico):
        ordem = OrdemServico(veiculo, mecanico)
        self.__ordens.append(ordem)
        return ordem

    def buscar_ordem(self, numero):
        for ordem in self.__ordens:
            if ordem.numero == numero:
                return ordem
        return None

    @singledispatchmethod
    def buscar_veiculos(self, criterio):
        raise TypeError("Busque por placa (texto) ou por Cliente.")

    @buscar_veiculos.register
    def _(self, placa: str):
        placa = placa.replace("-", "").upper()
        encontrados = []
        for cliente in self.__clientes:
            for veiculo in cliente.veiculos:
                if veiculo.placa == placa:
                    encontrados.append(veiculo)
        return encontrados

    @buscar_veiculos.register
    def _(self, cliente: Cliente):
        return list(cliente.veiculos)

    def ordens_por_situacao(self, situacao):
        encontradas = []
        for ordem in self.__ordens:
            if ordem.situacao == situacao:
                encontradas.append(ordem)
        return encontradas

    def faturamento(self):
        total = 0
        for ordem in self.ordens_por_situacao(SituacaoOrdem.FINALIZADA):
            total = total + ordem.valor_total()
        return round(total, 2)
