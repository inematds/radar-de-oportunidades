"""A conta da espera: quanto o dinheiro rende parado e quanto um negócio precisa dar para valer a troca.

Simplificações (de propósito): taxa constante, IR aplicado todo ano sobre o rendimento, sem taxas de banco.
Taxas-padrão conferidas em 23/12/2026: CDI 13,65% (Banco Central, série SGS 4389); IPCA de 12 meses até nov/2026
4,82% (IBGE, tabela 7060). A taxa muda: confira a de hoje e passe com --taxa e --inflacao.
"""
from math import ceil, log

TAXA, IR, INFLACAO, DATA = 13.65, 15.0, 4.82, "23/12/2026"
LIMITE_MESES = 360
RAMPA = 6  # regra do kit: meses até a sobra cheia, quando ninguém informa
PRAZO_ANOS = 10  # regra do kit: empate depois disso não vale a troca. Mude com --prazo.


def numero(nome, v, minimo=0.0, maximo=None):
    if v != v or v in (float("inf"), float("-inf")) or v < minimo or (maximo is not None and v > maximo):
        faixa = f"de {minimo:g} a {maximo:g}" if maximo is not None else f"a partir de {minimo:g}"
        raise ValueError(f"{nome}: use um número {faixa}")
    return float(v)


def espera(capital, taxa=TAXA, ir=IR, inflacao=INFLACAO):
    numero("capital", capital, 1); numero("taxa", taxa, 0, 100); numero("ir", ir, 0, 100)
    numero("inflacao", inflacao, 0, 100)
    bruto = taxa / 100
    liquido = bruto * (1 - ir / 100)
    real = (1 + liquido) / (1 + inflacao / 100) - 1
    linha = lambda r: {"taxa": r * 100, "por_ano": capital * r, "dobra": log(2) / log(1 + r) if r > 0 else None}
    return {"bruto": linha(bruto), "liquido": linha(liquido), "real": linha(real)}


def negocio(investimento, lucro_mes, trabalho_mes=0, rampa=0, premio=0, revenda=0, taxa=TAXA, ir=IR,
            prazo_anos=PRAZO_ANOS):
    """lucro_mes = o que sobra no mês antes de pagar você; trabalho_mes = quanto vale o seu mês de trabalho;
    rampa = meses até chegar no lucro cheio; premio = pontos ao ano a mais que você quer por correr risco;
    revenda = quanto do investimento (%) você recupera se fechar;
    prazo_anos = até quando você aceita esperar o empate. Paga a espera = alcança o mínimo E empata dentro do prazo."""
    numero("investimento", investimento, 1); numero("lucro_mes", lucro_mes, -1e12); numero("trabalho_mes", trabalho_mes)
    numero("rampa", rampa, 0, 120); numero("premio", premio, 0, 100); numero("revenda", revenda, 0, 100)
    numero("taxa", taxa, 0, 100); numero("ir", ir, 0, 100); numero("prazo_anos", prazo_anos, 1, 30)
    rampa = ceil(rampa)  # mês quebrado conta inteiro
    liquido = taxa / 100 * (1 - ir / 100)
    minimo = investimento * (liquido + premio / 100) / 12 + trabalho_mes
    m = (1 + liquido) ** (1 / 12) - 1
    parado, caixa, soma, volta, empate = float(investimento), 0.0, 0.0, None, None
    sobra = investimento * revenda / 100
    for mes in range(1, LIMITE_MESES + 1):
        cheio = min(1.0, mes / rampa) if rampa else 1.0
        ganho = lucro_mes * cheio - trabalho_mes
        parado *= 1 + m
        caixa = caixa * (1 + m) + ganho
        soma += ganho
        if volta is None and soma + sobra >= investimento:
            volta = mes
        if empate is None and caixa + sobra >= parado:
            empate = mes
        if volta and empate:
            break
    return {"minimo_mes": minimo, "paga_a_espera": lucro_mes >= minimo and empate is not None and empate <= prazo_anos * 12,
            "falta_mes": max(0.0, minimo - lucro_mes),
            "volta_meses": volta, "empate_meses": empate}
