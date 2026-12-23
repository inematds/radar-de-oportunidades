"""O filtro: confere a FORMA de cada oportunidade e a conta. Não julga se a ideia é boa nem se o link diz a verdade."""
from urllib.parse import urlparse

from .conta import IR, PRAZO_ANOS, RAMPA, TAXA, negocio

TEXTOS = ("nome", "quem_paga", "problema", "contra", "sinal_de_parar")
NUMEROS = ("investimento", "lucro_mes", "trabalho_mes", "capital_teste", "prazo_teste_dias")


def site(url):
    p = urlparse(url if isinstance(url, str) else "")
    h = (p.hostname or "").lower()
    return (h[4:] if h.startswith("www.") else h) if p.scheme in ("http", "https") and "." in h else ""


def avalia(o, capital, teto_teste=2.0, taxa=TAXA, ir=IR, premio=0.0, prazo_anos=PRAZO_ANOS):
    falta = [c for c in TEXTOS if not isinstance(o.get(c), str) or len(o[c].strip()) < 3]
    falta += [c for c in NUMEROS if isinstance(o.get(c), bool) or not isinstance(o.get(c), (int, float)) or o[c] < 0]
    rampa = o.get("meses_ate_lucro", RAMPA)  # campo opcional
    if isinstance(rampa, bool) or not isinstance(rampa, (int, float)) or not 0 <= rampa <= 120:
        falta.append("meses_ate_lucro")
    ev = o.get("evidencias") if isinstance(o.get("evidencias"), list) else []
    sites = {site(e.get("url")) for e in ev if isinstance(e, dict) and str(e.get("mostra", "")).strip()} - {""}
    if len(sites) < 2:
        falta.append("evidencias (2 sites diferentes, com o que cada um mostra)")
    r = {"nome": str(o.get("nome", "(sem nome)")), "sites": len(sites), "faltam": falta, "motivos": []}
    if falta:
        r["veredito"], r["motivos"] = "VOLTA PARA A PESQUISA", ["falta: " + ", ".join(falta)]
        return r
    if o["investimento"] < 1:
        r["veredito"], r["motivos"] = "VOLTA PARA A PESQUISA", ["investimento precisa ser maior que zero"]
        return r
    c = negocio(o["investimento"], o["lucro_mes"], o["trabalho_mes"], rampa, premio=premio, taxa=taxa, ir=ir, prazo_anos=prazo_anos)
    r.update(c)
    teto = capital * teto_teste / 100
    if not c["paga_a_espera"]:
        r["veredito"] = "NÃO PAGA A ESPERA"
        r["motivos"] = [motivo_espera(c, prazo_anos)]
    elif o["investimento"] > capital:
        r["veredito"], r["motivos"] = "NÃO CABE", ["o investimento passa do seu capital"]
    elif o["capital_teste"] > teto:
        r["veredito"], r["motivos"] = "DIMINUA O TESTE", [f"o teste passa do teto de {reais(teto)}"]
    elif not 1 <= o["prazo_teste_dias"] <= 90:
        r["veredito"], r["motivos"] = "DIMINUA O TESTE", ["o teste precisa caber em até 90 dias"]
    else:
        r["veredito"] = "TESTE PEQUENO"
        r["motivos"] = [f"teste de {reais(o['capital_teste'])} em {o['prazo_teste_dias']:g} dias; pare se: {o['sinal_de_parar']}"]
    return r


def motivo_espera(c, prazo_anos=PRAZO_ANOS):
    if c["falta_mes"] > 0:
        return f"faltam {reais(c['falta_mes'])} por mês para ganhar do dinheiro parado"
    quando = "não acontece em 30 anos" if c["empate_meses"] is None else f"só vem em {c['empate_meses']} meses"
    return f"o empate com o dinheiro parado {quando}, e o prazo é de {prazo_anos:g} anos"


def reais(v):
    return "R$ " + f"{v:,.0f}".replace(",", ".")
