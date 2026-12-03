# 🔧 Sistema de Oficina Mecânica

Trabalho Prático de **Tecnologia Orientada a Objetos (TOO)** — Bacharelado em Ciência da Computação
Professor: Mateus de Freitas Invernisi
Aluno: Felipe Rosset Herves

## 1. Tema e objetivo

Sistema em Python que simula o atendimento de uma **oficina mecânica** pelo terminal. O cliente informa seu nome,
o carro, a placa, o ano e o CPF. O sistema sorteia um mecânico e um conserto (cada conserto tem um preço próximo ao
de mercado), abre uma **ordem de serviço** e mostra o orçamento, quem atende, o número da ordem e a situação atual.

O cliente pode recusar o orçamento (a ordem é cancelada e o programa termina) ou aceitar (a ordem entra em reparo,
o sistema aguarda alguns segundos e avisa que o carro está pronto). Depois, o cliente digita o número da ordem
e vê que o conserto foi finalizado.

O objetivo é aplicar na prática os **quatro pilares da POO** e **três padrões de projeto**:
State e Factory (vistos em aula) e Strategy (pesquisado).

## 2. Estrutura do projeto

```
oficina_mecanica/
├── main.py                 # atendimento interativo no terminal
├── testes.py               # script de testes práticos
├── model/
│   ├── __init__.py
│   ├── enums.py            # SituacaoOrdem, TipoVeiculo
│   ├── excecoes.py         # DadoInvalidoError, TransicaoInvalidaError
│   ├── pessoa.py           # Pessoa, Cliente, Funcionario, Mecanico
│   ├── veiculo.py          # Veiculo, Carro, Moto, Caminhonete
│   ├── servico.py          # Servico
│   ├── ordem_servico.py    # OrdemServico (usa os padrões State e Strategy)
│   ├── estados.py          # padrão State: EstadoOrdem e os estados
│   ├── orcamentos.py       # padrão Strategy: Orcamento e as formas de cálculo
│   ├── fabrica.py          # padrão Factory: FabricaDeVeiculos
│   └── oficina.py          # Oficina (reúne tudo, sorteia mecânico e conserto)
└── README.md
```

## 3. Diagrama de classes (UML)

```mermaid
classDiagram
    class Pessoa {
        <<abstract>>
        -nome: str
        -cpf: str
        +papel()* str
        +resumo() str
    }
    class Cliente {
        -veiculos: list
        +adicionar_veiculo(veiculo)
    }
    class Funcionario {
        <<abstract>>
        -salario: float
        +calcular_comissao(valor) float
    }
    class Mecanico {
        +especialidade: str
        +calcular_comissao(valor) float
    }
    Pessoa <|-- Cliente
    Pessoa <|-- Funcionario
    Funcionario <|-- Mecanico

    class Veiculo {
        <<abstract>>
        -placa: str
        -ano: int
        +modelo: str
        +tipo()* str
        +fator_complexidade()* float
        +descrever() str
    }
    class Carro { +portas: int }
    class Moto { +cilindradas: int }
    class Caminhonete { +capacidade_kg: int }
    Veiculo <|-- Carro
    Veiculo <|-- Moto
    Carro <|-- Caminhonete

    class Servico {
        +descricao: str
        -valor: float
    }
    class OrdemServico {
        -numero: int
        -estado: EstadoOrdem
        -orcamento: Orcamento
        +adicionar_servico(descricao, valor)
        +iniciar_reparo()
        +aguardar_peca()
        +retomar_reparo()
        +finalizar()
        +cancelar()
        +valor_total() float
    }
    class Oficina {
        +abrir_ordem(veiculo, mecanico)
        +sortear_mecanico() Mecanico
        +sortear_conserto() tuple
        +buscar_ordem(numero) OrdemServico
        +buscar_veiculos(criterio)
        +faturamento() float
    }

    class EstadoOrdem {
        <<abstract>>
        +situacao()* SituacaoOrdem
    }
    class EstadoAberta
    class EstadoEmReparo
    class EstadoAguardandoPeca
    class EstadoFinalizada
    class EstadoCancelada
    EstadoOrdem <|-- EstadoAberta
    EstadoOrdem <|-- EstadoEmReparo
    EstadoOrdem <|-- EstadoAguardandoPeca
    EstadoOrdem <|-- EstadoFinalizada
    EstadoOrdem <|-- EstadoCancelada

    class Orcamento {
        <<abstract>>
        +nome()* str
        +calcular(subtotal, veiculo)* float
    }
    class OrcamentoPadrao
    class OrcamentoPromocional
    class OrcamentoUrgente
    Orcamento <|-- OrcamentoPadrao
    Orcamento <|-- OrcamentoPromocional
    Orcamento <|-- OrcamentoUrgente

    class FabricaDeVeiculos {
        +criar(tipo, placa, modelo, ano, detalhe) Veiculo
    }

    OrdemServico "1" *-- "0..*" Servico : composição
    OrdemServico o-- Veiculo : agregação
    OrdemServico o-- Mecanico : agregação
    OrdemServico --> EstadoOrdem : estado atual
    OrdemServico --> Orcamento : forma de orçamento
    Cliente o-- Veiculo : agregação
    Oficina o-- Cliente
    Oficina o-- Mecanico
    Oficina o-- OrdemServico
    FabricaDeVeiculos ..> Veiculo : cria
```

## 4. Classes

| Classe | Descrição |
|---|---|
| `Pessoa` (abstrata) | Base de todas as pessoas: nome e CPF validados. Obriga as filhas a implementar `papel()`. |
| `Cliente` | Dono dos veículos. Guarda a lista de veículos (agregação). |
| `Funcionario` (abstrata) | Nível intermediário: adiciona salário e `calcular_comissao()`. |
| `Mecanico` | Funcionário com especialidade; sobrescreve a comissão (5% da ordem). |
| `Veiculo` (abstrata) | Contrato dos veículos: placa e ano validados, `tipo()` e `fator_complexidade()` abstratos. |
| `Carro`, `Moto`, `Caminhonete` | Veículos concretos. `Caminhonete` herda de `Carro` (3 níveis). |
| `Servico` | Item de uma ordem (ex.: troca de óleo, R$ 250). Só existe dentro da ordem (composição). |
| `OrdemServico` | Núcleo do sistema. Guarda serviços, estado atual e forma de orçamento. |
| `EstadoOrdem` e filhas | Os 5 estados da ordem (padrão State). |
| `Orcamento` e filhas | As formas de calcular o orçamento (padrão Strategy). |
| `FabricaDeVeiculos` | Cria o veículo correto a partir do tipo (padrão Factory). |
| `Oficina` | Reúne clientes, mecânicos e ordens; sorteia mecânico e conserto; faz buscas e relatórios. |
| `SituacaoOrdem`, `TipoVeiculo` | Enums para valores fixos. |

## 5. Pilares da POO

**Abstração:** `Pessoa`, `Funcionario`, `Veiculo`, `EstadoOrdem` e `Orcamento` são classes abstratas
(`ABC` + `@abstractmethod`). Definem o contrato e não podem virar objeto. `Veiculo` também guarda só o que importa
para a oficina (placa, modelo, ano), sem detalhes irrelevantes como cor ou chassi.

**Encapsulamento:** atributos privados (`__placa`, `__cpf`, `__salario`, `__estado`...) acessados por
`@property` com setters que validam o dado (formato da placa, CPF com 11 dígitos, salário não negativo, ano entre 1940 e 2030,
valor do serviço maior que zero). Quando o dado é inválido, o setter lança um erro (`DadoInvalidoError`) e o objeto não é criado.
As listas internas são devolvidas como `tuple`, então ninguém as altera por fora.

**Herança:** hierarquias `Pessoa → Funcionario → Mecanico` e `Veiculo → Carro → Caminhonete`
(múltiplos níveis), com uso de `super().__init__()`.

**Polimorfismo:**
- *Inclusão (override):* `fator_complexidade()`, `descrever()`, `papel()` e `calcular_comissao()` têm comportamento próprio em cada classe.
- *Sobrecarga de operadores:* `__str__`, `__eq__`, `__len__` e `__contains__`.
- *Sobrecarga de método:* `Oficina.buscar_veiculos()` usa `@singledispatchmethod` e escolhe a versão pelo tipo do argumento (`str` busca por placa, `Cliente` busca pelos veículos dele).

**Relacionamentos:** *composição* (`OrdemServico` cria os `Servico` dentro de si) e *agregação* (veículo, mecânico e cliente são criados fora e passados para dentro).

## 6. Padrões de projeto

### State (visto em aula)
A ordem de serviço muda de comportamento conforme o estado. Em vez de `if situacao == ...` espalhados, cada estado é uma classe
(`estados.py`) que sabe quais ações aceita:

```
ABERTA ──iniciar_reparo──▶ EM REPARO ──aguardar_peca──▶ AGUARDANDO PEÇA
   │                          │  ▲                            │
   │                          │  └────── retomar_reparo ──────┘
   │                          └──finalizar──▶ FINALIZADA
   └────────── cancelar (em qualquer estado ativo) ──▶ CANCELADA
```
`OrdemServico` repassa cada ação ao estado atual. Ações que o estado não permite lançam `TransicaoInvalidaError`.
No atendimento: a ordem nasce ABERTA; se o cliente recusa o orçamento ela vai para CANCELADA; se aceita, vai para
EM REPARO e depois FINALIZADA.

### Factory (visto em aula)
`FabricaDeVeiculos.criar(TipoVeiculo.CARRO, placa, modelo, ano, 4)` devolve o objeto do tipo certo.
Quem usa não precisa decidir qual classe instanciar.

### Strategy (padrão adicional pesquisado)
O cálculo do orçamento varia conforme a situação. Cada regra é uma classe (`OrcamentoPadrao`, `OrcamentoPromocional` com desconto,
`OrcamentoUrgente` com acréscimo de 25%), e a ordem pode trocar de forma de orçamento em tempo de execução:
`ordem.orcamento = OrcamentoUrgente()`. No atendimento é usado o orçamento padrão.

## 7. Como executar

Requer **Python 3.8+**. Não há dependências externas (apenas `random` e `time`, que já vêm com o Python).

```bash
git clone <URL-DO-SEU-REPOSITORIO>
cd oficina_mecanica

python main.py      # atendimento interativo
python testes.py    # testes práticos (mostra OK ou FALHOU para cada teste)
```

### Exemplo de execução

```
==================================================
 MECÂNICA ST
==================================================
Informe seus dados para o atendimento.

Seu nome: Marcos Oliveira
Qual é o seu carro? Honda Civic
Placa: ABC-1D23
Ano: 2020
Seu CPF: 123.456.789-09

--------------------------------------------------
 ATENDIMENTO REGISTRADO
--------------------------------------------------
 Cliente         : Marcos Oliveira
 Veículo         : Carro Honda Civic (2020) - placa ABC1D23 - 4 portas
 Atendido por    : Diego Rocha (Suspensão e freios)
 Número da ordem : 1
 Situação atual  : ABERTA
 Conserto        : Troca do kit de embreagem
 Orçamento       : R$ 2200,00

Você aceita o orçamento? (s/n): s

Orçamento aceito! A ordem 1 está EM REPARO.
Consertando seu carro....

Carro Pronto....

Digite o número da sua ordem: abc
Digite apenas números.
Digite o número da sua ordem: 7
Ordem não encontrada.
Digite o número da sua ordem: 1

==================================================
 CONSERTO FINALIZADO!
==================================================
 Número da ordem : 1
 Situação        : FINALIZADA
 Atendido por    : Diego Rocha
 Conserto        : Troca do kit de embreagem

Obrigado pela preferência!
```

## 8. Funcionalidades

- Atendimento interativo: o cliente informa nome, carro, placa, ano e CPF, com validação e nova tentativa em caso de erro (não são aceitos carros anteriores a 1940)
- Criação do veículo por tipo (Factory)
- Sorteio do mecânico e do conserto, com preços próximos aos de mercado (de R$ 160 a R$ 2.200)
- Exibição do orçamento, do mecânico responsável, do número da ordem e da situação atual
- Aceitar ou recusar o orçamento: recusar cancela a ordem e encerra; aceitar leva a ordem para reparo e depois finalizada (State)
- Consulta da ordem pelo número, informando que o conserto foi finalizado
- Orçamento com três formas intercambiáveis (Strategy), com preço ajustado pelo tipo de veículo
- Comissão do mecânico (5%) calculada só quando a ordem é finalizada
- Tratamento de erros com `raise` e `try/except` (dados inválidos e ações não permitidas)
- Script de testes (`testes.py`) cobrindo pilares, padrões e regras de negócio

