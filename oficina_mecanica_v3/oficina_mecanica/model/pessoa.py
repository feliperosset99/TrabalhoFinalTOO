# pessoa.py: pessoas do sistema (Pessoa, Cliente, Funcionario e Mecanico).

from abc import ABC, abstractmethod

from model.excecoes import DadoInvalidoError


class Pessoa(ABC):
    def __init__(self, nome, cpf):
        self.nome = nome
        self.cpf = cpf

    @property
    def nome(self):
        return self.__nome

    @nome.setter
    def nome(self, valor):
        if not isinstance(valor, str) or valor.strip() == "":
            raise DadoInvalidoError("O nome não pode ser vazio.")
        self.__nome = valor.strip()

    @property
    def cpf(self):
        return self.__cpf

    @cpf.setter
    def cpf(self, valor):
        digitos = ""
        for caractere in str(valor):
            if caractere.isdigit():
                digitos = digitos + caractere

        if len(digitos) != 11:
            raise DadoInvalidoError("O CPF deve conter 11 dígitos.")
        self.__cpf = digitos

    @abstractmethod
    def papel(self):
        pass

    def resumo(self):
        return f"{self.papel()}: {self.nome} (CPF {self.cpf})"

    def __str__(self):
        return self.resumo()

    def __eq__(self, outro):
        return isinstance(outro, Pessoa) and self.cpf == outro.cpf


class Cliente(Pessoa):
    def __init__(self, nome, cpf):
        super().__init__(nome, cpf)
        self.__veiculos = []

    def papel(self):
        return "Cliente"

    @property
    def veiculos(self):
        return tuple(self.__veiculos)

    def adicionar_veiculo(self, veiculo):
        if veiculo not in self.__veiculos:
            self.__veiculos.append(veiculo)
            veiculo.dono = self


class Funcionario(Pessoa):
    def __init__(self, nome, cpf, salario):
        super().__init__(nome, cpf)
        self.salario = salario

    @property
    def salario(self):
        return self.__salario

    @salario.setter
    def salario(self, valor):
        if valor < 0:
            raise DadoInvalidoError("O salário não pode ser negativo.")
        self.__salario = float(valor)

    def calcular_comissao(self, valor_ordem):
        return 0.0


class Mecanico(Funcionario):
    def __init__(self, nome, cpf, salario, especialidade):
        super().__init__(nome, cpf, salario)
        self.especialidade = especialidade

    def papel(self):
        return "Mecânico"

    def calcular_comissao(self, valor_ordem):
        return round(valor_ordem * 0.05, 2)

    def resumo(self):
        return f"{super().resumo()} - especialidade: {self.especialidade}"
