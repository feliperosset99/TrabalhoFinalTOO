# fabrica.py: cria o veículo certo conforme o tipo (padrão Factory).

from model.enums import TipoVeiculo
from model.veiculo import Caminhonete, Carro, Moto


class FabricaDeVeiculos:
    def criar(self, tipo, placa, modelo, ano, detalhe):
        if tipo == TipoVeiculo.CARRO:
            return Carro(placa, modelo, ano, detalhe)
        elif tipo == TipoVeiculo.MOTO:
            return Moto(placa, modelo, ano, detalhe)
        elif tipo == TipoVeiculo.CAMINHONETE:
            return Caminhonete(placa, modelo, ano, 4, detalhe)
        else:
            raise ValueError(f"Tipo de veículo desconhecido: {tipo}")
