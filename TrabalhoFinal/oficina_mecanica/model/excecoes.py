# excecoes.py: erros próprios do sistema (dado inválido e ação não permitida).


class DadoInvalidoError(ValueError):
    pass


class TransicaoInvalidaError(Exception):
    pass
