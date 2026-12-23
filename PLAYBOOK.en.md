# Playbook: from idle cash to your first test, starting with an empty folder

## 1. What you’ll build

Radar de Oportunidades is a personal radar with a calculator that tells you how much a business needs to earn, an AI that finds opportunities and provides links, and a filter that only lets through opportunities worth a small test. It runs on your computer whenever you want.

```mermaid
flowchart LR
  A[🧠 How much I have] --> B[⚙️ Returns from waiting]
  B --> C[🤖 Scan with links]
  C --> D[🤖 AI devil's advocate]
  D --> E[⚙️ Filter]
  E -->|failed| C
  E -->|passed| F[🧠 Small test]
```

## 2. Before you start

- Python 3.9 or later. Tested with Python 3.12 on Ubuntu 24.04 on 23/12/2026.
- Claude Code or Codex, through your existing subscription. The scan counts toward your plan’s usage limit. Everything else runs without using that allowance.
- Node, optional, for one of the tests.

## 3. The final directory tree

```
radar-de-oportunidades/
├── kit/index.html, conta.js     the page you open in your browser
├── kit/filtro.js                the filter on the page
├── kit/pedido.js                the prompt text (single source of truth)
├── radar/conta.py               returns from waiting and the business benchmark
├── radar/filtro.py              the verdicts
├── radar/__main__.py            the commands
├── .claude/skills/varredura/    the steps the AI follows
├── exemplos/padarias/           a real scan
└── tests/test_radar.py          16 tests
```

## 4. Steps

### Step 1 — Folder and repository (🧠 you)

```bash
mkdir radar-de-oportunidades && cd radar-de-oportunidades && git init -b main
mkdir -p radar kit tests exemplos .claude/skills/varredura
```

Check with `ls -A` → `.claude .git exemplos kit radar tests`.

### Step 2 — The calculations (🤖 Claude Code or Codex)

Use this prompt.

> Create `radar/conta.py` using only the standard library. The function `espera(capital, taxa, ir, inflacao)` returns the annual gross, after-tax, and purchasing-power-adjusted returns, plus the number of years it takes to double the capital (`None` if it never doubles). The function `negocio(investimento, lucro_mes, trabalho_mes, rampa, premio, revenda, taxa, ir)` returns the monthly minimum, whether the business is worth pursuing over waiting (it meets the minimum and catches up within 10 years), the months to recover the investment, and the months to catch up with leaving the money invested, up to 360. Reject invalid numbers with `ValueError`. Write the tests first.

The finished file is [`radar/conta.py`](radar/conta.py). Once the command in step 5 is ready, run `python3 -m radar conta --capital 2000000` and check that the `Bruto` line shows `R$ 273.000 por ano`.

### Step 3 — The scan prompt (🧠 you and 🤖 AI)

The prompt lives in [`kit/pedido.js`](kit/pedido.js), between backticks, with the fields `{INTERESSE}`, `{CIDADE}`, `{CAPITAL}`, and `{HORAS}`. The four rounds are signals, candidates, counterarguments, and a test. Edit the text there. The page and the command both read from that file.

### Step 4 — The filter (🤖 AI)

Use this prompt.

> Create `radar/filtro.py`. Each opportunity is a dictionary containing the fields from the prompt. Apply the verdicts in this order. VOLTA PARA A PESQUISA (RETURN TO RESEARCH) applies when a field is missing or there are fewer than 2 distinct websites. Then come NÃO PAGA A ESPERA (DOESN’T BEAT WAITING), NÃO CABE (DOESN’T FIT), DIMINUA O TESTE (SCALE DOWN THE TEST) if it exceeds the spending cap or runs longer than 90 days, and TESTE PEQUENO (SMALL TEST). Always give the reason. The filter must state that it leaves the links unopened.

The finished file is [`radar/filtro.py`](radar/filtro.py).

### Step 5 — The commands and tests (🤖 AI)

The finished files are [`radar/__main__.py`](radar/__main__.py) and [`tests/test_radar.py`](tests/test_radar.py). The `radar/__init__.py` file can stay empty.

Run `python3 -m unittest discover -s tests` and check for `Ran 16 tests` and `OK`.

### Step 6 — The page (🤖 AI)

The [calculator](kit/index.html) uses [`kit/conta.js`](kit/conta.js) to run the same calculations in JavaScript. The calculator, commands, and examples all give their output in Portuguese. The [`kit/filtro.js`](kit/filtro.js) file applies the same filter. Two tests compare the page’s results with the program’s results. To check, open `kit/index.html` in your browser and enter `2.000.000` → `R$ 273.000 por ano`.

### Step 7 — The skill (🧠 you)

Save [`.claude/skills/varredura/SKILL.md`](.claude/skills/varredura/SKILL.md). It tells the AI to run the calculations, follow the prompt, save `oportunidades.json`, and show the filter results with the original numbers intact.

### Step 8 — The first scan (🤖 AI and 🧠 you)

```bash
claude "Use a skill varredura"
python3 -m radar filtro oportunidades.json --capital 200000
```

Check that each candidate gets a verdict and a reason. The real example is in [`exemplos/padarias/`](exemplos/padarias/).

## 5. Scheduling

Run the scan at your own pace, whenever the rate changes or you have a new topic to explore. If you’d like a monthly reminder, add one to your calendar.

## 6. Troubleshooting

| What happens | What to do |
|---|---|
| Everything goes back to research | The AI used two links from the same website. Ask for another source. |
| Everything passes the filter | Ask how each figure was calculated and rerun the filter with profit 30% lower. |
| The filter reports an invalid file | Ask the AI for raw JSON with no surrounding text. |

## 7. Next steps

- Set your own spending cap for the test (`--teto-teste`) and risk premium (`--premio`).
- Already have a business with sales data? Use [INEMA Business Discovery](https://github.com/inematds/inema-business-discovery).