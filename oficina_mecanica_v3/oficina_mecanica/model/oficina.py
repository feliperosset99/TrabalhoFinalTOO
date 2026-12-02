# oficina.py: a oficina, com mecânicos, clientes, ordens, sorteios e buscas.

import random
from functools import singledispatchmethod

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
            ("Troca de óleo e filtro", 250.0),
            ("Alinhamento e balanceamento", 160.0),
            ("Troca de pastilhas de freio", 380.0),
            ("Troca de bateria", 600.0),
            ("Troca de velas e cabos", 350.0),
            ("Higienização e gás do ar-condicionado", 380.0),
            ("Troca da correia dentada", 950.0),
            ("Troca dos amortecedores dianteiros", 1500.0),
            ("Troca do kit de embreagem", 2200.0),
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

    def cadastrar_cliente(self, cliente):
        if cliente not in self.__clientes:
            self.__clientes.append(cliente)

    def cadastrar_mecanico(self, mecanico):
        if mecanico not in self.__mecanicos:
            self.__mecanicos.append(mecanico)

    def sortear_mecanico(self):
        return random.choice(self.__mecanicos)

    def sortear_conserto(self):
        return random.choice(self.__consertos)

    def buscar_ordem(self, numero):
        for ordem in self.__ordens:
            if ordem.numero == numero:
                return ordem
        return None

    def abrir_ordem(self, veiculo, mecanico):
        ordem = OrdemServico(veiculo, mecanico)
        self.__ordens.append(ordem)
        return ordem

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
