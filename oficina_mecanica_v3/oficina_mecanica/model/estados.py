# estados.py: estados da ordem de serviço (padrão State).

from abc import ABC, abstractmethod

from model.enums import SituacaoOrdem
from model.excecoes import TransicaoInvalidaError


class EstadoOrdem(ABC):
    @abstractmethod
    def situacao(self):
        pass

    def permite_alteracao(self):
        return False

    def iniciar_reparo(self, ordem):
        self._negar("iniciar o reparo")

    def aguardar_peca(self, ordem):
        self._negar("aguardar peça")

    def retomar_reparo(self, ordem):
        self._negar("retomar o reparo")

    def finalizar(self, ordem):
        self._negar("finalizar")

    def cancelar(self, ordem):
        self._negar("cancelar")

    def _negar(self, acao):
        raise TransicaoInvalidaError(
            f"Não é possível {acao}: a ordem está {self.situacao().value}."
        )


class EstadoAberta(EstadoOrdem):
    def situacao(self):
        return SituacaoOrdem.ABERTA

    def permite_alteracao(self):
        return True

    def iniciar_reparo(self, ordem):
        if len(ordem) == 0:
            raise TransicaoInvalidaError(
                "Adicione ao menos um serviço antes de iniciar o reparo."
            )
        ordem._mudar_estado(EstadoEmReparo())

    def cancelar(self, ordem):
        ordem._mudar_estado(EstadoCancelada())


class EstadoEmReparo(EstadoOrdem):
    def situacao(self):
        return SituacaoOrdem.EM_REPARO

    def permite_alteracao(self):
        return True

    def aguardar_peca(self, ordem):
        ordem._mudar_estado(EstadoAguardandoPeca())

    def finalizar(self, ordem):
        ordem._mudar_estado(EstadoFinalizada())

    def cancelar(self, ordem):
        ordem._mudar_estado(EstadoCancelada())


class EstadoAguardandoPeca(EstadoOrdem):
    def situacao(self):
        return SituacaoOrdem.AGUARDANDO_PECA

    def permite_alteracao(self):
        return True

    def retomar_reparo(self, ordem):
        ordem._mudar_estado(EstadoEmReparo())

    def cancelar(self, ordem):
        ordem._mudar_estado(EstadoCancelada())


class EstadoFinalizada(EstadoOrdem):
    def situacao(self):
        return SituacaoOrdem.FINALIZADA


class EstadoCancelada(EstadoOrdem):
    def situacao(self):
        return SituacaoOrdem.CANCELADA
