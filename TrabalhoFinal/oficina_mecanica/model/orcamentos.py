# orcamentos.py: formas de calcular o orçamento (padrão Strategy).

from abc import ABC, abstractmethod


class Orcamento(ABC):
    @abstractmethod
    def nome(self):
        pass

    @abstractmethod
    def calcular(self, subtotal, veiculo):
        pass


class OrcamentoPadrao(Orcamento):
    def nome(self):
        return "Padrão"

    def calcular(self, subtotal, veiculo):
        return round(subtotal * veiculo.fator_complexidade(), 2)


class OrcamentoPromocional(Orcamento):
    def __init__(self, desconto):
        self.desconto = desconto

    def nome(self):
        return "Promocional"

    def calcular(self, subtotal, veiculo):
        base = subtotal * veiculo.fator_complexidade()
        return round(base * (1 - self.desconto), 2)


class OrcamentoUrgente(Orcamento):
    def nome(self):
        return "Urgente"

    def calcular(self, subtotal, veiculo):
        base = subtotal * veiculo.fator_complexidade()
        return round(base * 1.25, 2)
