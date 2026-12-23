"""Uso: python3 -m radar conta|negocio|pedido|filtro --help"""
import argparse
import json
import re
import sys
from pathlib import Path

from . import conta as c
from .filtro import avalia, motivo_espera, reais

RAIZ = Path(__file__).resolve().parent.parent
pc = lambda v: f"{v:.2f}".replace(".", ",") + "%"
nb = lambda v: f"{v:.1f}".replace(".", ",")


def pedido(interesse, cidade, capital, horas):
    t = re.search(r"PEDIDO\s*=\s*`(.*?)`", (RAIZ / "kit/pedido.js").read_text(encoding="utf-8"), re.S).group(1)
    for k, v in {"INTERESSE": interesse, "CIDADE": cidade, "CAPITAL": reais(capital), "HORAS": str(horas)}.items():
        t = t.replace("{" + k + "}", v)
    return t


def main(a=None):
    p = argparse.ArgumentParser(prog="radar", description="A conta da espera, a varredura com IA e o filtro.")
    s = p.add_subparsers(dest="cmd", required=True)

    def taxas(x):
        x.add_argument("--taxa", type=float, default=c.TAXA, help=f"%% ao ano (padrão {c.TAXA}, CDI de {c.DATA})")
        x.add_argument("--ir", type=float, default=c.IR, help="%% de imposto sobre o rendimento (padrão 15, mais de 2 anos)")
    x = s.add_parser("conta", help="quanto o dinheiro rende parado"); taxas(x)
    x.add_argument("--capital", type=float, required=True)
    x.add_argument("--inflacao", type=float, default=c.INFLACAO, help=f"%% em 12 meses (padrão {c.INFLACAO}, IPCA até nov/2026)")
    x = s.add_parser("negocio", help="quanto um negócio precisa dar"); taxas(x)
    x.add_argument("--investimento", type=float, required=True)
    x.add_argument("--lucro-mes", type=float, required=True, help="o que sobra no mês antes de pagar você")
    x.add_argument("--trabalho-mes", type=float, default=0, help="quanto vale o seu mês de trabalho")
    x.add_argument("--rampa", type=int, default=c.RAMPA, help="meses até o lucro cheio (padrão 6)")
    x.add_argument("--premio", type=float, default=0, help="pontos ao ano a mais que você quer pelo risco")
    x.add_argument("--revenda", type=float, default=0, help="%% do investimento que você recupera se fechar")
    x.add_argument("--prazo", type=float, default=c.PRAZO_ANOS, help="anos que você aceita esperar o empate (padrão 10)")
    x.add_argument("--capital", type=float, help="seu dinheiro, para avisar se o negócio não cabe")
    x = s.add_parser("pedido", help="o pedido de varredura para colar na sua IA")
    x.add_argument("--interesse", required=True); x.add_argument("--cidade", default="Brasil")
    x.add_argument("--capital", type=float, required=True); x.add_argument("--horas", type=int, default=10)
    x = s.add_parser("filtro", help="passa o oportunidades.json pelo filtro"); taxas(x)
    x.add_argument("arquivo"); x.add_argument("--capital", type=float, required=True)
    x.add_argument("--teto-teste", type=float, default=2, help="%% do capital que o teste pode gastar (padrão 2)")
    x.add_argument("--premio", type=float, default=0)
    x.add_argument("--prazo", type=float, default=c.PRAZO_ANOS, help="anos que você aceita esperar o empate (padrão 10)")
    a = p.parse_args(a)
    try:
        if a.cmd == "conta":
            r = c.espera(a.capital, a.taxa, a.ir, a.inflacao)
            print(f"{reais(a.capital)} parados, a {pc(a.taxa)} ao ano")
            for k, n in (("bruto", "Bruto"), ("liquido", "Depois do imposto"), ("real", "Poder de compra")):
                d = "não dobra" if r[k]["dobra"] is None else f"dobra em {nb(r[k]['dobra'])} anos"
                print(f"  {n:<18} {pc(r[k]['taxa']):>7}  {reais(r[k]['por_ano']):>13} por ano  {d}")
            print("Simplificação: taxa constante. Não é promessa de rendimento nem recomendação de investimento.")
        elif a.cmd == "negocio":
            r = c.negocio(a.investimento, a.lucro_mes, a.trabalho_mes, a.rampa, a.premio, a.revenda, a.taxa, a.ir, a.prazo)
            m = lambda v: "não acontece em 30 anos" if v is None else f"{v} meses"
            print(f"O negócio precisa sobrar {reais(r['minimo_mes'])} por mês. Você estimou {reais(a.lucro_mes)}.")
            if a.capital and a.investimento > a.capital:
                print(f"Não cabe: faltam {reais(a.investimento - a.capital)} para montar.")
            print("Paga a espera." if r["paga_a_espera"] else f"Não paga a espera: {motivo_espera(r, a.prazo)}.")
            print(f"O investimento volta em: {m(r['volta_meses'])}\nEmpata com o dinheiro parado em: {m(r['empate_meses'])}")
        elif a.cmd == "pedido":
            print(pedido(a.interesse, a.cidade, a.capital, a.horas))
        else:
            c.numero("capital", a.capital, 1); c.numero("teto-teste", a.teto_teste, 0, 100)
            d = json.loads(Path(a.arquivo).read_text(encoding="utf-8"))
            itens = d.get("oportunidades") if isinstance(d, dict) else d
            if not isinstance(itens, list) or not itens or not all(isinstance(i, dict) for i in itens):
                raise ValueError("o arquivo precisa ter uma lista de oportunidades")
            for o in itens:
                r = avalia(o, a.capital, a.teto_teste, a.taxa, a.ir, a.premio, a.prazo)
                print(f"[{r['veredito']}] {r['nome']}\n    " + "; ".join(r["motivos"]))
            print("\nO filtro confere campos, número de sites e a conta. Ele não abre os links nem sabe se a estimativa é boa: isso é com você.")
    except (ValueError, OSError) as e:
        sys.exit(f"radar: {e}")


if __name__ == "__main__":
    main()
