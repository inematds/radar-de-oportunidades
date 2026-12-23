# Playbook: do dinheiro parado ao primeiro teste, a partir da pasta vazia

## 1. O que você vai construir

Um radar pessoal: uma calculadora que diz quanto um negócio precisa dar, uma IA que procura oportunidades com link e um filtro que só deixa passar o que merece um teste pequeno. Roda no seu computador, quando você quiser.

```mermaid
flowchart LR
  A[🧠 Quanto eu tenho] --> B[⚙️ Conta da espera]
  B --> C[🤖 Varredura com link]
  C --> D[🤖 IA do contra]
  D --> E[⚙️ Filtro]
  E -->|falhou| C
  E -->|passou| F[🧠 Teste pequeno]
```

## 2. Antes de começar

- Python 3.9 ou mais novo. Testado com Python 3.12, Ubuntu 24.04, em 23/12/2026.
- Claude Code ou Codex, pela assinatura que você já tem. A varredura gasta a cota do plano; o resto não gasta nada.
- Node, opcional, para um dos testes.

## 3. A árvore final

```
radar-de-oportunidades/
├── kit/index.html, conta.js     a página no navegador
├── kit/filtro.js                o filtro dentro da página
├── kit/pedido.js                o texto do pedido (fonte única)
├── radar/conta.py               a conta da espera e a régua do negócio
├── radar/filtro.py              os vereditos
├── radar/__main__.py            os comandos
├── .claude/skills/varredura/    a receita que a IA segue
├── exemplos/padarias/           uma varredura real
└── tests/test_radar.py          16 testes
```

## 4. Passos

### Passo 1 — Pasta e repositório (🧠 você)
```bash
mkdir radar-de-oportunidades && cd radar-de-oportunidades && git init -b main
mkdir -p radar kit tests exemplos .claude/skills/varredura
```
Conferência: `ls -A` → `.claude .git exemplos kit radar tests`.

### Passo 2 — A conta (🤖 Claude Code ou Codex)
Pedido:
> Crie `radar/conta.py` só com a biblioteca padrão. Função `espera(capital, taxa, ir, inflacao)`: rendimento bruto, depois do imposto e em poder de compra, por ano, e em quantos anos dobra (`None` se não dobra). Função `negocio(investimento, lucro_mes, trabalho_mes, rampa, premio, revenda, taxa, ir)`: mínimo por mês, se paga a espera (alcança o mínimo e empata em até 10 anos), meses até o investimento voltar e meses até empatar com o dinheiro parado, até 360. Recuse números inválidos com `ValueError`. Escreva os testes antes.

Arquivo pronto: [`radar/conta.py`](radar/conta.py). Conferência, com o comando do passo 5 pronto: `python3 -m radar conta --capital 2000000` → a linha `Bruto` mostra `R$ 273.000 por ano`.

### Passo 3 — O pedido de varredura (🧠 você e 🤖 IA)
O texto fica em [`kit/pedido.js`](kit/pedido.js), entre crases, com os campos `{INTERESSE}`, `{CIDADE}`, `{CAPITAL}` e `{HORAS}`. As quatro rodadas são sinais, candidatas, contra e teste. Mude o texto só ali: a página e o comando leem do mesmo lugar.

### Passo 4 — O filtro (🤖 IA)
Pedido:
> Crie `radar/filtro.py`. Cada oportunidade é um dicionário com os campos do pedido. Vereditos nesta ordem: VOLTA PARA A PESQUISA (campo faltando ou menos de 2 sites diferentes), NÃO PAGA A ESPERA, NÃO CABE, DIMINUA O TESTE (acima do teto ou de 90 dias), TESTE PEQUENO. Sempre com o motivo. Ele não abre links e tem de dizer isso.

Arquivo pronto: [`radar/filtro.py`](radar/filtro.py).

### Passo 5 — Os comandos e os testes (🤖 IA)
Arquivos prontos: [`radar/__main__.py`](radar/__main__.py) e [`tests/test_radar.py`](tests/test_radar.py). O `radar/__init__.py` pode ficar vazio.
Conferência: `python3 -m unittest discover -s tests` → `Ran 16 tests` e `OK`.

### Passo 6 — A página (🤖 IA)
[`kit/index.html`](kit/index.html) usa [`kit/conta.js`](kit/conta.js), a mesma conta em JavaScript. O [`kit/filtro.js`](kit/filtro.js) repete o filtro. Dois testes comparam a página com o programa. Conferência: abra `kit/index.html` no navegador e digite `2.000.000` → `R$ 273.000 por ano`.

### Passo 7 — A skill (🧠 você)
Salve [`.claude/skills/varredura/SKILL.md`](.claude/skills/varredura/SKILL.md). Ela manda a IA fazer a conta, seguir o pedido, salvar `oportunidades.json` e mostrar o filtro sem mexer nos números.

### Passo 8 — A primeira varredura (🤖 IA e 🧠 você)
```bash
claude "Use a skill varredura"
python3 -m radar filtro oportunidades.json --capital 200000
```
Conferência: cada candidata sai com um veredito e um motivo. O exemplo real está em [`exemplos/padarias/`](exemplos/padarias/).

## 5. Agendamento

Não precisa. A graça é ir com calma: refaça a varredura quando a taxa mudar ou quando você tiver um assunto novo. Se quiser um lembrete mensal, ponha no seu calendário.

## 6. Quando der errado

| O que acontece | O que fazer |
|---|---|
| Tudo volta para a pesquisa | a IA usou dois links do mesmo site: peça outra fonte |
| Tudo passa no filtro | desconfie das estimativas: peça a conta de cada valor e teste com lucro 30% menor |
| O filtro diz que o arquivo está errado | peça à IA o JSON puro, sem texto antes ou depois |

## 7. Próximos passos

- Troque o teto do teste (`--teto-teste`) e o prêmio pelo risco (`--premio`) pelos seus.
- Já tem empresa com dados de vendas? Use o [INEMA Business Discovery](https://github.com/inematds/inema-business-discovery).
