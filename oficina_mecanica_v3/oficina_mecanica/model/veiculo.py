# veiculo.py: veículos atendidos pela oficina (Veiculo, Carro, Moto e Caminhonete).

from abc import ABC, abstractmethod

from model.excecoes import DadoInvalidoError


class Veiculo(ABC):
    def __init__(self, placa, modelo, ano):
        self.placa = placa
        self.modelo = modelo
        self.ano = ano
        self._dono = None

    @property
    def placa(self):
        return self.__placa

    @placa.setter
    def placa(self, valor):
        limpa = str(valor).replace("-", "").strip().upper()

        formato_ok = (
            len(limpa) == 7
            and limpa[0:3].isalpha()
            and limpa[3].isdigit()
            and limpa[4].isalnum()
            and limpa[5:7].isdigit()
        )
        if not formato_ok:
            raise DadoInvalidoError(f"Placa inválida: {valor}")
        self.__placa = limpa

    @property
    def ano(self):
        return self.__ano

    @ano.setter
    def ano(self, valor):
        if valor < 1940 or valor > 2030:
            raise DadoInvalidoError(f"Ano inválido: {valor} (são aceitos carros de 1940 a 2030)")
        self.__ano = valor

    @property
    def dono(self):
        return self._dono

    @dono.setter
    def dono(self, cliente):
        self._dono = cliente

    @abstractmethod
    def tipo(self):
        pass

    @abstractmethod
    def fator_complexidade(self):
        pass

    def descrever(self):
        return f"{self.tipo()} {self.modelo} ({self.ano}) - placa {self.placa}"

    def resumo(self):
        return self.descrever()

    def __str__(self):
        return self.descrever()

    def __eq__(self, outro):
        return isinstance(outro, Veiculo) and self.placa == outro.placa


class Carro(Veiculo):
    def __init__(self, placa, modelo, ano, portas):
        super().__init__(placa, modelo, ano)
        self.portas = portas

    def tipo(self):
        return "Carro"

    def fator_complexidade(self):
        return 1.0

    def descrever(self):
        return f"{super().descrever()} - {self.portas} portas"


class Moto(Veiculo):
    def __init__(self, placa, modelo, ano, cilindradas):
        super().__init__(placa, modelo, ano)
        self.cilindradas = cilindradas

    def tipo(self):
        return "Moto"

    def fator_complexidade(self):
        return 0.8

    def descrever(self):
        return f"{super().descrever()} - {self.cilindradas}cc"


class Caminhonete(Carro):
    def __init__(self, placa, modelo, ano, portas, capacidade_kg):
        super().__init__(placa, modelo, ano, portas)
        self.capacidade_kg = capacidade_kg

    def tipo(self):
        return "Caminhonete"

    def fator_complexidade(self):
        return 1.4

    def descrever(self):
        return f"{super().descrever()} - carga {self.capacidade_kg}kg"
