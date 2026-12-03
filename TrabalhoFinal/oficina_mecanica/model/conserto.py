# conserto.py: conserto do catálogo da oficina, com descrição, valor e a especialidade que o faz.


class Conserto:
    def __init__(self, descricao, valor, especialidade):
        self.descricao = descricao
        self.valor = valor
        self.especialidade = especialidade

    def __str__(self):
        valor = f"{self.valor:.2f}".replace(".", ",")
        return f"{self.descricao} - R$ {valor}"
