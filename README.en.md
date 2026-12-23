# Radar de Oportunidades: AI looks for a business opportunity while your money waits

[![Radar de Oportunidades](guia/assets/banner-en.jpg)](https://inematds.github.io/radar-de-oportunidades/guia/en/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## What it is

Radar de Oportunidades is a free kit for anyone who has some money saved and is thinking about starting a business. It reverses the usual order. Before paying for premises, renovations, and inventory, you calculate what your money could earn while you wait, use AI to find real problems people pay to solve, and run each idea through a filter. You run a small test only if the idea could earn more than waiting. All you need for the calculator is a browser. For the scan, you need an AI that can search the web. The kit makes no bank or investment recommendations and promises no results.

**Prompt to paste into your AI (Claude Code or Codex):**

> Read the repository at https://github.com/inematds/radar-de-oportunidades (the README and the skill in .claude/skills/varredura). Explain in plain language what it does and what it doesn't promise. Wait for my approval before installing or changing anything. Once I approve, download the kit into a folder of mine, run the tests, and show me that they passed. Then ask me what field I know, what city I'm in, how much money I can put toward this, and how many hours a week I have, and run the full scan.

## 📖 User guide

- Full guide **https://inematds.github.io/radar-de-oportunidades/guia/en/**
- Browser calculator **https://inematds.github.io/radar-de-oportunidades/kit/**

The calculator, commands, and examples all produce output in Portuguese.

**Where can I download it?** Download the kit directly from the repository at https://github.com/inematds/radar-de-oportunidades. There is no installer.

## The three views

| View | Where | What it covers |
|---|---|---|
| **Roadmap** (understand it) | [the guide](https://inematds.github.io/radar-de-oportunidades/guia/en/) | why leaving your money where it is can compete with starting a business, the 3 parts, and common questions |
| **Playbook** (build it from scratch) | [PLAYBOOK.en.md](PLAYBOOK.en.md) | from an empty folder to your first filtered scan |
| **Kit** (ready-to-use components) | this repository | the calculator, prompt, skill, and filter, with 13 tests |

---

## Technical setup

Tested on Ubuntu 24.04 with Python 3.12 on 23/12/2026. The only requirement is Python (3.9 or later), with no dependencies. Node is optional and is used by the test that compares the web page with the command-line program.

```bash
git clone https://github.com/inematds/radar-de-oportunidades.git && cd radar-de-oportunidades
python3 -m unittest discover -s tests                 # 13 tests
python3 -m radar conta --capital 2000000              # what your money earns while you wait
python3 -m radar negocio --investimento 1000000 --lucro-mes 30000 --trabalho-mes 10000 --rampa 12
python3 -m radar pedido --interesse "padarias" --cidade "Curitiba" --capital 200000 --horas 10
python3 -m radar filtro exemplos/padarias/oportunidades.json --capital 200000
```

The default rates as of 23/12/2026 are CDI at 13,65% (Central Bank of Brazil, series 4389) and 12-month IPCA inflation at 4,82% (IBGE, table 7060, through Nov 2026). These rates change. Use `--taxa` and `--inflacao` to enter the current rates.

### How the calculation works

- **Net return** = rate × (1 − tax). The 15% tax rate applies after 2 years. The rate is higher before then.
- **Change in purchasing power** = (1 + net return) ÷ (1 + inflation) − 1.
- **Minimum monthly business profit** = investment × (net return + risk premium) ÷ 12 + the value of your work.
- **Break-even** = the month when what the business has earned, including returns on those earnings, catches up with what your money would have grown to while you waited.
- The calculation assumes a constant rate, annual tax on earnings, and zero fees.

### Filter verdicts

| Verdict | When it applies |
|---|---|
| `VOLTA PARA A PESQUISA` (Go back to research) | a field is missing or there is no evidence from 2 different websites |
| `NÃO PAGA A ESPERA` (Earns less than waiting) | estimated profit falls below the monthly minimum |
| `NÃO CABE` (Over budget) | the investment exceeds your available capital |
| `DIMINUA O TESTE` (Scale down the test) | the test costs more than 2% of your capital (`--teto-teste`) or takes more than 90 days |
| `TESTE PEQUENO` (Run a small test) | the idea passed every check. The filter leaves verification of the links and assessment of the estimate to you. |

### Files

| File | Purpose |
|---|---|
| `kit/index.html`, `kit/conta.js` | the browser calculator |
| `kit/pedido.js` | the single source for the scan prompt, shared by the web page and the command |
| `radar/conta.py`, `radar/filtro.py` | the calculation and the filter |
| `.claude/skills/varredura/SKILL.md` | the instructions the AI follows |
| `exemplos/padarias/` | a real scan from 23/12/2026, with links |
| `tests/test_radar.py` | the test suite |

### What the tests cover

The R$ 2 million simulation, inflation above the return, the minimum business profit, break-even after the initial investment has been recovered, a business that never breaks even, invalid inputs, matching calculations in the web page and the command-line program, all verdicts, two links from the same site, a fake link, an empty field, a completed prompt, and an invalid file.

## The process from start to finish

🧠 you (or the session with Nei) · ⚙️ script · 🤖 AI

1. 🧠 Check the current rate and inflation figures from the Central Bank of Brazil and IBGE.
2. ⚙️ Calculate what your money earns while you wait with `python3 -m radar conta --capital <valor>`.
3. ⚙️ Generate the prompt with `python3 -m radar pedido --interesse "<assunto>" --capital <valor>`.
4. 🤖 Run the scan with the skill using `claude "Use a skill varredura"`. This produces `oportunidades.json`.
5. ⚙️ Filter the results with `python3 -m radar filtro oportunidades.json --capital <valor>`.
6. 🧠 Open the links, talk to potential customers, and decide whether to run the test.
7. ⚙️ After changing the kit, run `python3 -m unittest discover -s tests` and `git push`. GitHub Pages publishes the changes.

## License

MIT.