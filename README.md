# Radar de Oportunidades: a IA procura o negócio enquanto o seu dinheiro espera

[![Radar de Oportunidades](guia/assets/banner.jpg)](https://inematds.github.io/radar-de-oportunidades/guia/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## O que é

O Radar de Oportunidades é um kit gratuito para quem tem um dinheiro guardado e pensa em abrir um negócio. Ele inverte a ordem: antes de pagar ponto, reforma e estoque, você calcula quanto o dinheiro rende parado, usa a IA para procurar problemas reais que alguém paga para resolver e passa cada ideia por um filtro. Você só testa, e pequeno, a ideia que paga mais do que a espera. Para a conta e o filtro basta um navegador. Para a varredura, uma IA que pesquise na internet. O kit não recomenda banco nem investimento e não promete resultado.

**Pedido para colar na sua IA (Claude Code ou Codex):**

> Leia o repositório https://github.com/inematds/radar-de-oportunidades (o README e a skill em .claude/skills/varredura). Me explique em linguagem simples o que ele faz e o que ele não promete. Não instale nem mude nada antes do meu sim. Com o meu sim: baixe o kit numa pasta minha, rode os testes e me mostre que passaram. Depois me pergunte o assunto que eu conheço, a minha cidade, quanto dinheiro eu tenho para isso e quantas horas por semana, e faça a varredura completa.

## 📖 Guia de uso

- Guia completo: **https://inematds.github.io/radar-de-oportunidades/guia/**
- Calculadora no navegador: **https://inematds.github.io/radar-de-oportunidades/kit/**

**Onde baixar?** Não há instalador: é este repositório, https://github.com/inematds/radar-de-oportunidades.

## As três visões

| Visão | Onde | O que traz |
|---|---|---|
| **Roadmap** (entender) | [o guia](https://inematds.github.io/radar-de-oportunidades/guia/) | por que o dinheiro parado virou concorrente do negócio, as 3 partes, as dúvidas |
| **Playbook** (construir do zero) | [PLAYBOOK.md](PLAYBOOK.md) | da pasta vazia à primeira varredura filtrada |
| **Kit** (as peças prontas) | este repositório | calculadora, pedido, skill e filtro, com 16 testes |

## Quanto custa

O guia, a calculadora e o filtro são grátis e o kit não cobra por uso. Só a varredura usa IA: você precisa de uma que pesquise na internet, e ela gasta o limite do seu plano. Confira o preço da assinatura no site oficial.

- **🧠 IA:** Pesquisa problemas reais na internet, com link, monta as ideias e tenta derrubar cada uma. Gasta o limite do seu plano.
- **⚙️ Programa, sem IA:** A conta da espera, o texto do pedido e o filtro. Rodam no navegador ou no computador, sem gastar IA.

## O que vem no kit

Este kit serve para comparar uma ideia de negócio com o seu dinheiro parado, procurar problemas reais com a IA e separar o que merece um teste pequeno. Para isso, você recebe:

**As peças principais**

- **[Conta da espera](kit/conta.js)**: mostra quanto o dinheiro rende parado: bruto, depois do imposto e descontada a inflação. É simulação, com taxa constante.
- **[Régua do negócio](kit/index.html)**: calcula quanto precisa sobrar por mês e em quantos meses o negócio empata com o dinheiro parado.
- **[Pedido de varredura](kit/pedido.js)**: orienta a IA em quatro rodadas: achar sinais com link, juntar ideias, tentar derrubar cada uma e desenhar um teste.
- **[Filtro das ideias](kit/filtro.js)**: confere os campos, se há dois sites diferentes e a conta. Dá um veredito com o motivo, mas não abre os links.
- **[Receita para a IA](.claude/skills/varredura/SKILL.md)**: guia a IA do começo ao fim: pergunta o que falta, faz a conta, pesquisa, salva a lista e mostra o filtro.

**O que vem junto**

- **[Programa para o computador](radar/)**: faz a conta, a régua, o pedido e o filtro por comandos. Deixa mudar o teto do teste e o prêmio pelo risco. Pede Python.
- **[Exemplo das padarias](exemplos/padarias/)**: mostra uma varredura de 23/12/2026, com links, cinco ideias e filtro. Os valores das ideias, em reais, são estimativas da IA.
- **[Playbook](PLAYBOOK.md)**: ensina a montar o kit da pasta vazia à primeira varredura, com pedidos para a IA e conferências. Tem em três idiomas.
- **[Testes automáticos](tests/test_radar.py)**: conferem as contas, os vereditos e se a página e o programa chegam ao mesmo resultado. Essa comparação pede o Node.

---

## Instalação técnica

Testado em Ubuntu 24.04 com Python 3.12, em 23/12/2026. Só Python (3.9 ou mais novo), sem dependências. O Node é opcional: serve para o teste que compara a página com o programa.

```bash
git clone https://github.com/inematds/radar-de-oportunidades.git && cd radar-de-oportunidades
python3 -m unittest discover -s tests                 # 16 testes
python3 -m radar conta --capital 2000000              # quanto rende parado
python3 -m radar negocio --investimento 1000000 --lucro-mes 30000 --trabalho-mes 10000 --rampa 12
python3 -m radar pedido --interesse "padarias" --cidade "Curitiba" --capital 200000 --horas 10
python3 -m radar filtro exemplos/padarias/oportunidades.json --capital 200000
```

Taxas-padrão de 23/12/2026: CDI 13,65% (Banco Central, série 4389) e IPCA de 12 meses 4,82% (IBGE, tabela 7060, até nov/2026). Elas mudam: passe as de hoje com `--taxa` e `--inflacao`.

### Como a conta funciona

- **Rendimento líquido** = taxa × (1 − imposto). O imposto de 15% vale para mais de 2 anos; antes é maior.
- **Poder de compra** = (1 + líquido) ÷ (1 + inflação) − 1.
- **Mínimo por mês do negócio** = investimento × (líquido + prêmio pelo risco) ÷ 12 + o seu trabalho.
- **Paga a espera** = alcança o mínimo **e** empata com o dinheiro parado em até 10 anos (regra do kit; mude com `--prazo`). A conta inclui os meses até chegar na sobra cheia: 6, se ninguém disser.
- **Empate** = o mês em que o que o negócio já deu (e rendeu) alcança o que o dinheiro teria virado parado.
- Simplificações: taxa constante, imposto cobrado todo ano sobre o rendimento, sem tarifas.

### Os vereditos do filtro

| Veredito | Quando |
|---|---|
| `VOLTA PARA A PESQUISA` | falta campo, ou não há prova de 2 sites diferentes |
| `NÃO PAGA A ESPERA` | o lucro estimado fica abaixo do mínimo por mês, ou o empate não vem no prazo |
| `NÃO CABE` | o investimento passa do seu capital |
| `DIMINUA O TESTE` | o teste passa de 2% do capital (`--teto-teste`) ou de 90 dias |
| `TESTE PEQUENO` | passou em tudo. Não é garantia: o filtro não abre os links nem julga a estimativa |

### Arquivos

| Arquivo | Para que serve |
|---|---|
| `kit/index.html`, `kit/conta.js`, `kit/filtro.js` | a página: conta, pedido e filtro no navegador |
| `kit/pedido.js` | a fonte única do pedido de varredura (página e comando leem daqui) |
| `radar/conta.py`, `radar/filtro.py` | a conta e o filtro |
| `.claude/skills/varredura/SKILL.md` | a receita que a IA segue |
| `exemplos/padarias/` | uma varredura real de 23/12/2026, com links |
| `tests/test_radar.py` | a suíte |

### O que os testes cobrem

A simulação de R$ 2 milhões, inflação maior que o rendimento, mínimo do negócio, empate depois da volta do investimento, negócio que nunca empata, entradas inválidas, negócio que passa do mínimo mas não empata no prazo, a página dando a mesma conta e os mesmos vereditos do programa, todos os vereditos, dois links do mesmo site, link falso, campo vazio, pedido preenchido e arquivo inválido.

## O processo, do início ao fim

🧠 você (ou a sessão com o Nei) · ⚙️ script · 🤖 IA

1. 🧠 Conferir a taxa e a inflação de hoje no Banco Central e no IBGE.
2. ⚙️ Fazer a conta da espera: `python3 -m radar conta --capital <valor>`.
3. ⚙️ Gerar o pedido: `python3 -m radar pedido --interesse "<assunto>" --capital <valor>`.
4. 🤖 Rodar a varredura com a skill: `claude "Use a skill varredura"`. Sai `oportunidades.json`.
5. ⚙️ Filtrar: `python3 -m radar filtro oportunidades.json --capital <valor>`.
6. 🧠 Abrir os links, conversar com possíveis clientes e decidir se faz o teste.
7. ⚙️ Mudou algo no kit: `python3 -m unittest discover -s tests` e `git push` (o GitHub Pages publica).

## Licença

MIT.
