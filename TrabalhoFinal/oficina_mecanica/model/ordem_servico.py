# ordem_servico.py: ordem de serviço com seus serviços, estado atual, orçamento e avaliação.

from model.enums import SituacaoOrdem
from model.estados import EstadoAberta
from model.excecoes import DadoInvalidoError, TransicaoInvalidaError
from model.orcamentos import OrcamentoPadrao
from model.servico import Servico


class OrdemServico:
    proximo_numero = 1

    def __init__(self, veiculo, mecanico):
        self.__numero = OrdemServico.proximo_numero
        OrdemServico.proximo_numero = OrdemServico.proximo_numero + 1
        self.__veiculo = veiculo
        self.__mecanico = mecanico
        self.__servicos = []
        self.__estado = EstadoAberta()
        self.__orcamento = OrcamentoPadrao()
        self.__historico = [SituacaoOrdem.ABERTA]
        self.__avaliacao = None

    @property
    def numero(self):
        return self.__numero

    @property
    def veiculo(self):
        return self.__veiculo

    @property
    def mecanico(self):
        return self.__mecanico

    @property
    def situacao(self):
        return self.__estado.situacao()

    @property
    def servicos(self):
        return tuple(self.__servicos)

    @property
    def historico(self):
        return tuple(self.__historico)

    @property
    def avaliacao(self):
        return self.__avaliacao

    @property
    def orcamento(self):
        return self.__orcamento

    @orcamento.setter
    def orcamento(self, novo):
        self.__orcamento = novo

    def subtotal(self):
        total = 0
        for servico in self.__servicos:
            total = total + servico.valor
        return total

    def valor_total(self):
        return self.__orcamento.calcular(self.subtotal(), self.__veiculo)

    def comissao_mecanico(self):
        if self.situacao != SituacaoOrdem.FINALIZADA:
            return 0.0
        return self.__mecanico.calcular_comissao(self.valor_total())

    def adicionar_servico(self, descricao, valor):
        if not self.__estado.permite_alteracao():
            raise TransicaoInvalidaError(
                f"Não é possível adicionar serviços: a ordem está {self.situacao.value}."
            )
        self.__servicos.append(Servico(descricao, valor))

    def avaliar(self, nota):
        if self.situacao != SituacaoOrdem.FINALIZADA:
            raise TransicaoInvalidaError("Só é possível avaliar uma ordem finalizada.")
        if nota < 1 or nota > 5:
            raise DadoInvalidoError("A avaliação deve ser de 1 a 5 estrelas.")
        self.__avaliacao = nota

    def iniciar_reparo(self):
        self.__estado.iniciar_reparo(self)

    def aguardar_peca(self):
        self.__estado.aguardar_peca(self)

    def retomar_reparo(self):
        self.__estado.retomar_reparo(self)

    def finalizar(self):
        self.__estado.finalizar(self)

    def cancelar(self):
        self.__estado.cancelar(self)

    def _mudar_estado(self, novo_estado):
        self.__estado = novo_estado
        self.__historico.append(novo_estado.situacao())

    def __len__(self):
        return len(self.__servicos)

    def __contains__(self, descricao):
        for servico in self.__servicos:
            if servico.descricao == descricao:
                return True
        return False

    def resumo(self):
        return (
            f"OS #{self.numero} [{self.situacao.value}] - {self.veiculo.placa} | "
            f"{len(self)} serviço(s) | total R$ {self.valor_total():.2f} "
            f"({self.__orcamento.nome()})"
        )

    def __str__(self):
        return self.resumo()
