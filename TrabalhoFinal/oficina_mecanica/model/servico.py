# servico.py: item de uma ordem de serviço, com descrição e valor.

from model.excecoes import DadoInvalidoError


class Servico:
    def __init__(self, descricao, valor):
        self.descricao = descricao
        self.valor = valor

    @property
    def valor(self):
        return self.__valor

    @valor.setter
    def valor(self, novo_valor):
        if novo_valor <= 0:
            raise DadoInvalidoError("O valor do serviço deve ser maior que zero.")
        self.__valor = float(novo_valor)

    def __str__(self):
        return f"{self.descricao} - R$ {self.valor:.2f}"
