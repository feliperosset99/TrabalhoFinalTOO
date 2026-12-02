# enums.py: valores fixos do sistema (situações da ordem e tipos de veículo).

from enum import Enum


class SituacaoOrdem(Enum):
    ABERTA = "ABERTA"
    EM_REPARO = "EM REPARO"
    AGUARDANDO_PECA = "AGUARDANDO PEÇA"
    FINALIZADA = "FINALIZADA"
    CANCELADA = "CANCELADA"


class TipoVeiculo(Enum):
    CARRO = "CARRO"
    MOTO = "MOTO"
    CAMINHONETE = "CAMINHONETE"
