# Playbook: From idle cash to your first test, starting with an empty folder

## 1. What you’ll build

Radar de Oportunidades is your personal opportunity radar. A calculator shows how much a business needs to earn, an AI searches for opportunities and provides source links, and a filter only passes opportunities worth a small test. It runs on your computer whenever you want.

```mermaid
flowchart LR
  A[🧠 How much money I have] --> B[⚙️ Calculate the return on idle cash]
  B --> C[🤖 Search with source links]
  C --> D[🤖 AI plays devil’s advocate]
  D --> E[⚙️ Filter]
  E -->|failed| C
  E -->|passed| F[🧠 Small test]
```

## 2. Before you start

- Python 3.9 or later. Tested with Python 3.12 on Ubuntu 24.04 on 23/12/2026.
- Claude Code or Codex through your existing subscription. The search uses your plan’s quota. Everything else is free.
- Node is optional and used for one of the tests.

## 3. Final directory tree

```
radar-de-oportunidades/
├── kit/index.html, conta.js     the browser-based calculator
├── kit/pedido.js                the search prompt (single source of truth)
├── radar/conta.py               the return on idle cash and the business benchmark
├── radar/filtro.py              the verdicts
├── radar/__main__.py            the commands
├── .claude/skills/varredura/    the instructions the AI follows
├── exemplos/padarias/           a real search
└── tests/test_radar.py          13 tests
```

## 4. Steps

### Step 1 — Folder and repository (🧠 you)
```bash
mkdir radar-de-oportunidades && cd radar-de-oportunidades && git init -b main
mkdir -p radar kit tests exemplos .claude/skills/varredura
```
Check that `ls -A` returns `.claude .git exemplos kit radar tests`.

### Step 2 — The calculation (🤖 Claude Code or Codex)
Use this prompt:

> Create `radar/conta.py` using only the standard library. The `espera(capital, taxa, ir, inflacao)` function should calculate the annual gross return, after-tax return, and return in purchasing power terms, along with how many years it takes for the capital to double (`None` if it never doubles). The `negocio(investimento, lucro_mes, trabalho_mes, rampa, premio, revenda, taxa, ir)` function should calculate the minimum monthly profit, the number of months until the investment pays for itself, and the number of months until it matches the return on idle cash, up to 360. Raise `ValueError` for invalid numbers. Write the tests first.

See the finished file at [`radar/conta.py`](radar/conta.py). Once the command from step 5 is ready, run `python3 -m radar conta --capital 2000000` and check that the `Bruto` line shows `R$ 273.000 por ano`.

### Step 3 — The search prompt (🧠 you and 🤖 AI)
The prompt lives in [`kit/pedido.js`](kit/pedido.js) between backticks, with the fields `{INTERESSE}`, `{CIDADE}`, `{CAPITAL}`, and `{HORAS}`. The four rounds are signals, candidates, counterarguments, and testing. Edit the prompt there. The page and the command read it from the same file.

### Step 4 — The filter (🤖 AI)
Use this prompt:

> Create `radar/filtro.py`. Each opportunity is a dictionary with the fields from the search prompt. Apply the verdicts in this order. VOLTA PARA A PESQUISA (RETURN TO RESEARCH) when a field is missing or there are fewer than 2 distinct sites. NÃO PAGA A ESPERA (DOESN’T BEAT THE RETURN ON IDLE CASH). NÃO CABE (DOESN’T FIT). DIMINUA O TESTE (SCALE DOWN THE TEST) when it exceeds the cap or takes more than 90 days. TESTE PEQUENO (SMALL TEST). Always explain the reason. The filter must state that it leaves links unopened.

See the finished file at [`radar/filtro.py`](radar/filtro.py).

### Step 5 — Commands and tests (🤖 AI)
See the finished files at [`radar/__main__.py`](radar/__main__.py) and [`tests/test_radar.py`](tests/test_radar.py). `radar/__init__.py` can stay empty.

Run `python3 -m unittest discover -s tests` and check for `Ran 13 tests` and `OK`.

### Step 6 — The page (🤖 AI)
The [calculator](kit/index.html) uses [`kit/conta.js`](kit/conta.js), which implements the same calculation in JavaScript. The calculator, commands, and examples all return output in Portuguese. One of the tests compares the two implementations. Open `kit/index.html` in your browser, enter `2.000.000`, and check that it shows `R$ 273.000 por ano`.

### Step 7 — The skill (🧠 you)
Save [`.claude/skills/varredura/SKILL.md`](.claude/skills/varredura/SKILL.md). It tells the AI to run the calculation, follow the search prompt, save `oportunidades.json`, and show the filter’s results with the original numbers intact.

### Step 8 — The first search (🤖 AI and 🧠 you)
```bash
claude "Use a skill varredura"
python3 -m radar filtro oportunidades.json --capital 200000
```
Check that every candidate gets a verdict and a reason. See a real example in [`exemplos/padarias/`](exemplos/padarias/).

## 5. Scheduling

You can run it whenever you need it. Take your time and rerun the search when the interest rate changes or you have a new topic in mind. If you’d like a monthly reminder, add one to your calendar.

## 6. Troubleshooting

| What happens | What to do |
|---|---|
| Everything goes back to research | The AI used two links from the same site. Ask for another source. |
| Everything passes the filter | Question the estimates. Ask how each figure was calculated and rerun the numbers with 30% lower profit. |
| The filter says the file is invalid | Ask the AI for raw JSON with no surrounding text. |

## 7. Next steps

- Set your own test cap (`--teto-teste`) and risk premium (`--premio`).
- Already have a business with sales data? Use [INEMA Business Discovery](https://github.com/inematds/inema-business-discovery).