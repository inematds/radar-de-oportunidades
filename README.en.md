# Radar de Oportunidades: AI looks for a business while your money waits

[![Radar de Oportunidades](guia/assets/banner-en.jpg)](https://inematds.github.io/radar-de-oportunidades/guia/en/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## What it is

Radar de Oportunidades is a free kit for anyone who has some money set aside and is thinking about starting a business. It reverses the usual order. Before paying for a location, renovations, and inventory, you calculate what your money earns while you wait, use AI to look for real problems people pay to solve, and run each idea through a filter. You only run a small test on an idea that earns more than waiting. All you need for the calculation and the filter is a browser. For the scan, you need an AI that can search the web. The kit does not recommend banks or investments and does not promise results.

**Prompt to paste into your AI (Claude Code or Codex)**

> Read the repository at https://github.com/inematds/radar-de-oportunidades (the README and the skill in .claude/skills/varredura). Explain in plain language what it does and what it does not promise. Do not install or change anything until I say yes. Once I say yes, download the kit into a folder of mine, run the tests, and show me that they passed. Then ask me what field I know, what city I’m in, how much money I have for this, and how many hours a week I can commit. Then run the full scan.

## 📖 User guide

- Full guide **https://inematds.github.io/radar-de-oportunidades/guia/en/**
- Browser calculator **https://inematds.github.io/radar-de-oportunidades/kit/**. The calculator, commands, and examples give results in Portuguese.

**Where can I download it?** Get the kit directly from the repository at https://github.com/inematds/radar-de-oportunidades. There is no installer.

## The three views

| View | Where | What it covers |
|---|---|---|
| **Roadmap** (understand it) | [the guide](https://inematds.github.io/radar-de-oportunidades/guia/en/) | why letting your money earn interest became an alternative to starting a business, the 3 parts, and common questions |
| **Playbook** (build it from scratch) | [PLAYBOOK.en.md](PLAYBOOK.en.md) | from an empty folder to your first scan with filtered results |
| **Kit** (ready-to-use components) | this repository | calculator, prompt, skill, and filter, with 16 tests |

## How much it costs

The guide, the calculator, and the filter are free, and the kit doesn’t charge for use. Only the scan uses AI: you need one that can search the web, and it counts against your plan’s limit. Check the subscription price on the official website.

- **🧠 AI:** Searches the web for real problems, with links, puts together the ideas, and looks for reasons each one might fail. It counts against your plan’s limit.
- **⚙️ Software, no AI:** The numbers behind waiting, the prompt text, and the filter. They run in your browser or on your computer, without using any AI.

## What’s in the kit

This kit helps you compare a business idea with the money you already have invested, search for real problems with AI, and pick out what deserves a small test. Here’s what you get:

**The main pieces**

- **[Cost of waiting](kit/conta.js)**: shows how much your money earns while you wait: before tax, after tax, and after inflation. It's a simulation that assumes a constant rate.
- **[Business benchmark](kit/index.html)**: calculates how much profit you need each month and how many months it would take for the business to match what you'd earn by leaving your money where it is.
- **[Scan prompt](kit/pedido.js)**: guides the AI through four rounds: find signals with links, gather ideas, challenge each one, and design a test.
- **[Idea filter](kit/filtro.js)**: checks the fields, whether there are two different sites, and the numbers. It gives a verdict with the reason, but it doesn't open the links.
- **[Recipe for the AI (in Portuguese)](.claude/skills/varredura/SKILL.md)**: guides the AI from start to finish: it asks for missing information, runs the numbers, does the research, saves the list, and shows the filter results.

**What's included**

- **[Computer program](radar/)**: runs the calculation, the benchmark, the prompt, and the filter through commands. It lets you change the test spending cap and the risk premium. Requires Python.
- **[Bakery example](exemplos/padarias/)**: shows a scan from December 23, 2026, with links, five ideas, and the filter. The amounts are in Brazilian reais, and the business figures are AI estimates.
- **[Playbook](PLAYBOOK.en.md)**: teaches you how to build the kit, from an empty folder to your first scan, with prompts for the AI and checkpoints. It's available in three languages.
- **[Automated tests](tests/test_radar.py)**: check the calculations, the verdicts, and whether the page and the program reach the same result. That comparison requires Node.

---

## Technical setup

Tested on Ubuntu 24.04 with Python 3.12 on 23/12/2026. The kit requires only Python (3.9 or newer) and has no dependencies. Node is optional and is used for the test that compares the browser page with the command-line program.

```bash
git clone https://github.com/inematds/radar-de-oportunidades.git && cd radar-de-oportunidades
python3 -m unittest discover -s tests                 # 16 tests
python3 -m radar conta --capital 2000000              # what your money earns while you wait
python3 -m radar negocio --investimento 1000000 --lucro-mes 30000 --trabalho-mes 10000 --rampa 12
python3 -m radar pedido --interesse "padarias" --cidade "Curitiba" --capital 200000 --horas 10
python3 -m radar filtro exemplos/padarias/oportunidades.json --capital 200000
```

The default rates as of 23/12/2026 are a CDI rate of 13,65% (Brazil’s Central Bank, series 4389) and 12-month IPCA inflation of 4,82% (IBGE, table 7060, through Nov/2026). These rates change. Pass today’s rates with `--taxa` and `--inflacao`.

### How the calculation works

- **Net return** = rate × (1 − tax). The 15% tax rate applies after more than 2 years. The rate is higher before then.
- **Purchasing power change** = (1 + net return) ÷ (1 + inflation) − 1.
- **Minimum monthly business profit** = investment × (net return + risk premium) ÷ 12 + the value of your labor.
- **Pays more than waiting** = meets the monthly minimum **and** catches up with what your money would have grown to within 10 years (the kit’s default, which you can change with `--prazo`). The calculation includes the months it takes to reach the full monthly surplus. The default is 6.
- **Catch-up point** = the month when the accumulated business proceeds, including the returns they earned, reach what your money would have grown to if you had left it alone.
- The calculation assumes a constant rate, annual tax on earnings, and no fees.

### Filter verdicts

| Verdict | When it applies |
|---|---|
| `VOLTA PARA A PESQUISA` (Go back to research) | a field is missing, or there is no evidence from 2 different websites |
| `NÃO PAGA A ESPERA` (Doesn’t beat waiting) | estimated profit falls below the monthly minimum, or the business fails to catch up within the time limit |
| `NÃO CABE` (Over budget) | the investment exceeds your available capital |
| `DIMINUA O TESTE` (Scale down the test) | the test costs more than 2% of your capital (`--teto-teste`) or takes more than 90 days |
| `TESTE PEQUENO` (Run a small test) | the idea passed every check. This verdict offers no guarantee since the filter does not open the links or assess the estimate |

### Files

| File | Purpose |
|---|---|
| `kit/index.html`, `kit/conta.js`, `kit/filtro.js` | the browser page for the calculation, prompt, and filter |
| `kit/pedido.js` | the single source for the scan prompt, used by both the browser page and the command |
| `radar/conta.py`, `radar/filtro.py` | the calculation and the filter |
| `.claude/skills/varredura/SKILL.md` | the instructions the AI follows |
| `exemplos/padarias/` | a real scan from 23/12/2026, with links |
| `tests/test_radar.py` | the test suite |

### What the tests cover

The R$ 2 million simulation, inflation higher than the return, the minimum monthly business profit, catching up after recovering the initial investment, a business that never catches up, invalid inputs, a business that exceeds the monthly minimum but fails to catch up within the time limit, matching calculations and verdicts in the browser page and the command-line program, every verdict, two links from the same website, a fake link, an empty field, a populated prompt, and an invalid file.

## The process, from start to finish

🧠 you (or a session with Nei) · ⚙️ script · 🤖 AI

1. 🧠 Check today’s rate and inflation figures from Brazil’s Central Bank and IBGE.
2. ⚙️ Calculate what your money earns while you wait with `python3 -m radar conta --capital <valor>`.
3. ⚙️ Generate the prompt with `python3 -m radar pedido --interesse "<assunto>" --capital <valor>`.
4. 🤖 Run the scan with the skill using `claude "Use a skill varredura"`. This produces `oportunidades.json`.
5. ⚙️ Filter the results with `python3 -m radar filtro oportunidades.json --capital <valor>`.
6. 🧠 Open the links, talk to potential customers, and decide whether to run the test.
7. ⚙️ If you change the kit, run `python3 -m unittest discover -s tests` and `git push` (GitHub Pages publishes it).

## License

MIT.