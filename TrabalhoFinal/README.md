# 🔧 Sistema de Oficina Mecânica

Trabalho Prático de **Tecnologia Orientada a Objetos (TOO)** — Bacharelado em Ciência da Computação
Professor: Mateus de Freitas Invernisi
Aluno: **[SEU NOME AQUI]**

## 1. Tema e objetivo

Sistema em Python que simula o atendimento da **Mecânica ST** pelo terminal. O cliente informa seu nome, o carro,
a placa, o ano e o CPF. Em seguida, o sistema mostra o menu de mecânicos com suas especialidades. Ao escolher um
mecânico, o cliente recebe uma **recomendação** de conserto (da especialidade dele) e vê o menu de consertos
disponíveis, com a recomendação destacada. Depois de escolher o conserto, o sistema abre uma **ordem de serviço** e
mostra o orçamento, quem atende, o número da ordem e a situação atual.

O cliente pode recusar o orçamento (a ordem é cancelada e o programa termina) ou aceitar (a ordem entra em reparo,
o sistema aguarda alguns segundos e avisa que o carro está pronto). Depois, o cliente digita o número da ordem,
vê que o conserto foi finalizado e deixa uma avaliação de 1 a 5 estrelas.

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
│   ├── conserto.py         # Conserto (item do catálogo de consertos)
│   ├── ordem_servico.py    # OrdemServico (usa os padrões State e Strategy)
│   ├── estados.py          # padrão State: EstadoOrdem e os estados
│   ├── orcamentos.py       # padrão Strategy: Orcamento e as formas de cálculo
│   ├── fabrica.py          # padrão Factory: FabricaDeVeiculos
│   └── oficina.py          # Oficina (reúne tudo, catálogo, recomendação e buscas)
└── README.md
```


## 3. Classes

| Classe | Descrição |
|---|---|
| `Pessoa` (abstrata) | Base de todas as pessoas: nome e CPF validados. Obriga as filhas a implementar `papel()`. |
| `Cliente` | Dono dos veículos. Guarda a lista de veículos (agregação). |
| `Funcionario` (abstrata) | Nível intermediário: adiciona salário e `calcular_comissao()`. |
| `Mecanico` | Funcionário com especialidade; sobrescreve a comissão (5% da ordem). |
| `Veiculo` (abstrata) | Contrato dos veículos: placa e ano validados, `tipo()` e `fator_complexidade()` abstratos. |
| `Carro`, `Moto`, `Caminhonete` | Veículos concretos. `Caminhonete` herda de `Carro` (3 níveis). |
| `Servico` | Item de uma ordem (ex.: troca de óleo, R$ 250). Só existe dentro da ordem (composição). |
| `Conserto` | Item do catálogo da oficina: descrição, valor e a especialidade do mecânico que o recomenda. |
| `OrdemServico` | Núcleo do sistema. Guarda serviços, estado atual, forma de orçamento e a avaliação do cliente. |
| `EstadoOrdem` e filhas | Os 5 estados da ordem (padrão State). |
| `Orcamento` e filhas | As formas de calcular o orçamento (padrão Strategy). |
| `FabricaDeVeiculos` | Cria o veículo correto a partir do tipo (padrão Factory). |
| `Oficina` | Reúne clientes, mecânicos, ordens e o catálogo de consertos; recomenda conserto; faz buscas e relatórios. |
| `SituacaoOrdem`, `TipoVeiculo` | Enums para valores fixos. |

## 4. Pilares da POO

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

**Relacionamentos:** *composição* (`OrdemServico` cria os `Servico` dentro de si; `Oficina` cria as ordens e o catálogo de consertos) e *agregação* (veículo, mecânico e cliente são criados fora e passados para dentro).

## 5. Padrões de projeto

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

## 6. Como executar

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
 NOSSOS MECÂNICOS
--------------------------------------------------
 1 - Carlos Mendes (Motor e injeção)
 2 - Diego Rocha (Suspensão e freios)
 3 - Rafael Costa (Elétrica e ar-condicionado)
 4 - Marcelo Pires (Câmbio e embreagem)

Digite o número do mecânico: 9
Opção inválida.
Digite o número do mecânico: 2

Diego Rocha analisou o seu Honda Civic e recomenda: Troca de pastilhas de freio.

--------------------------------------------------
 CONSERTOS DISPONÍVEIS
--------------------------------------------------
  1 - Troca de óleo e filtro - R$ 250,00
  2 - Troca de velas e cabos - R$ 350,00
  3 - Troca da correia dentada - R$ 950,00
  4 - Alinhamento e balanceamento - R$ 160,00
  5 - Troca de pastilhas de freio - R$ 380,00  <- recomendado
  6 - Troca dos amortecedores dianteiros - R$ 1500,00
  7 - Troca de bateria - R$ 600,00
  8 - Higienização e gás do ar-condicionado - R$ 380,00
  9 - Troca do óleo do câmbio - R$ 300,00
 10 - Troca do kit de embreagem - R$ 2200,00

Digite o número do conserto que você quer fazer: abc
Opção inválida.
Digite o número do conserto que você quer fazer: 5

--------------------------------------------------
 ATENDIMENTO REGISTRADO
--------------------------------------------------
 Cliente         : Marcos Oliveira
 Veículo         : Carro Honda Civic (2020) - placa ABC1D23 - 4 portas
 Atendido por    : Diego Rocha (Suspensão e freios)
 Número da ordem : 1
 Situação atual  : ABERTA
 Conserto        : Troca de pastilhas de freio
 Orçamento       : R$ 380,00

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
 Conserto        : Troca de pastilhas de freio

Deixe sua avaliação de 1 a 5 estrelas: 7
Erro: A avaliação deve ser de 1 a 5 estrelas.
Deixe sua avaliação de 1 a 5 estrelas: 5

Sua avaliação: ★★★★★
Obrigado! Você é o melhor cliente que essa mecânica já teve!
```

## 7. Funcionalidades

- Atendimento interativo: o cliente informa nome, carro, placa, ano e CPF, com validação e nova tentativa em caso de erro (não são aceitos carros anteriores a 1940)
- Criação do veículo por tipo (Factory)
- Menu de mecânicos com suas especialidades
- Recomendação de conserto feita pelo mecânico escolhido, de acordo com a sua especialidade
- Menu de consertos disponíveis (10 opções, de R$ 160 a R$ 2.200, com valores próximos aos de mercado), com a recomendação destacada
- Exibição do orçamento, do mecânico responsável, do número da ordem e da situação atual
- Aceitar ou recusar o orçamento: recusar cancela a ordem e encerra; aceitar leva a ordem para reparo e depois finalizada (State)
- Consulta da ordem pelo número, informando que o conserto foi finalizado
- Avaliação do atendimento de 1 a 5 estrelas, com resposta diferente para notas baixas (1 a 3) e altas (4 e 5)
- Orçamento com três formas intercambiáveis (Strategy), com preço ajustado pelo tipo de veículo
- Comissão do mecânico (5%) calculada só quando a ordem é finalizada
- Tratamento de erros com `raise` e `try/except` (dados inválidos e ações não permitidas)
- Script de testes (`testes.py`) cobrindo pilares, padrões e regras de negócio

## 8. Detalhamento de Aprendizado

Dificuldades encontradas: Aplicar o padrão de projeto, pra mim foi difícil entender de forma objetiva em que situações devo aplicar cada padrão de projeto. Sintaxe do python, como não tenho costume de usar essa linguagem, a falta de conhecimento de algumas ferramentas do python atrapalha um pouco.

Como resolvi: Tentei pensar em situações hipotéticas que poderiam ocorrer e não fariam sentido, como no caso de haver 2 semanas de treino, sendo que geralmente a semana se repete. Sobre a sintaxe da linguagem, a IA auxiliou com isso.
Principal aprendizado: A utilização de uma ferramenta se torna fácil quando surge a necessidade de utilizá-la para corrigir um problema, e não o contrário.

## 9. Declaração de Uso de IA

Ferramenta e modelo: Claude Code, modelo Claude Opus 5.5.
Partes em que foi usada: estruturação das classes, implementação do código (classes, padrões Factory e Singleton, menu), escrita do README e algumas funções do código.

Aprendizado com o uso: É necessário uma supervisão sobre o projeto com a utilização da IA. É importante saber exatamente o que pretende fazer, para não criar complexidade desnecessária. Também, ao utilizar IA, a estrutura base e o corpo do projeto devem ser muito bem definidos pelo desenvolvedor.
