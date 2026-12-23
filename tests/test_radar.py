import io, json, shutil, subprocess, tempfile, unittest
from contextlib import redirect_stdout
from pathlib import Path
from radar import conta, filtro
from radar.__main__ import main, pedido

RAIZ = Path(__file__).resolve().parent.parent
BOA = dict(nome="Teste", quem_paga="lojas", problema="perde venda", contra="já existe concorrente", sinal_de_parar="ninguém paga",
           evidencias=[dict(url="https://a.com.br/x", mostra="queixa"), dict(url="https://b.org/y", mostra="preço")],
           investimento=20000, lucro_mes=5000, trabalho_mes=3000, capital_teste=1500, prazo_teste_dias=30)


def roda(*a):
    s = io.StringIO()
    with redirect_stdout(s):
        main(list(a))
    return s.getvalue()


class Conta(unittest.TestCase):
    def test_tabela_dos_2_milhoes(self):
        r = conta.espera(2_000_000)
        self.assertEqual([round(r[k]["por_ano"], -3) for k in ("bruto", "liquido", "real")], [273000, 232000, 129000])
        self.assertEqual([round(r[k]["dobra"], 1) for k in ("bruto", "liquido", "real")], [5.4, 6.3, 11.1])

    def test_inflacao_maior_que_rendimento_nao_dobra(self):
        self.assertIsNone(conta.espera(1000, taxa=3, inflacao=8)["real"]["dobra"])

    def test_minimo_do_negocio(self):
        r = conta.negocio(1_000_000, 20000, 10000)
        self.assertAlmostEqual(r["minimo_mes"], 1_000_000 * .116025 / 12 + 10000, places=6)
        self.assertTrue(r["paga_a_espera"])

    def test_empate_vem_depois_da_volta(self):
        r = conta.negocio(1_000_000, 30000, 10000, rampa=6)
        self.assertGreater(r["empate_meses"], r["volta_meses"])

    def test_nunca_empata(self):
        r = conta.negocio(1_000_000, 9000)
        self.assertFalse(r["paga_a_espera"]); self.assertIsNone(r["empate_meses"])

    def test_entradas_ruins(self):
        for f in (lambda: conta.espera(0), lambda: conta.espera(float("nan")), lambda: conta.espera(10, taxa=-1),
                  lambda: conta.negocio(0, 1), lambda: conta.negocio(10, 1, rampa=999)):
            self.assertRaises(ValueError, f)

    @unittest.skipUnless(shutil.which("node"), "sem node")
    def test_pagina_faz_a_mesma_conta(self):
        js = ("const c=require(process.argv[1]);console.log(JSON.stringify([c.espera(2e6,13.65,15,4.82),"
              "c.negocio(1e6,30000,10000,6,5,20,13.65,15),c.negocio(1e6,9000,0,0,0,0,13.65,15)]))")
        d = json.loads(subprocess.run(["node", "-e", js, str(RAIZ / "kit/conta.js")], capture_output=True, text=True, check=True).stdout)
        py = [conta.espera(2e6), conta.negocio(1e6, 30000, 10000, 6, 5, 20), conta.negocio(1e6, 9000)]
        self.assertAlmostEqual(d[0]["real"]["dobra"], py[0]["real"]["dobra"], places=6)
        for a, b in zip(d[1:], py[1:]):
            self.assertAlmostEqual(a.pop("minimo_mes"), b.pop("minimo_mes"), places=4)
            self.assertAlmostEqual(a.pop("falta_mes"), b.pop("falta_mes"), places=4)
            self.assertEqual(a, b)


class Filtro(unittest.TestCase):
    v = lambda s, **k: filtro.avalia({**BOA, **k}, 200000)["veredito"]

    def test_vereditos(self):
        self.assertEqual(self.v(), "TESTE PEQUENO")
        self.assertEqual(self.v(lucro_mes=3100), "NÃO PAGA A ESPERA")
        self.assertEqual(self.v(capital_teste=9000), "DIMINUA O TESTE")
        self.assertEqual(self.v(prazo_teste_dias=200), "DIMINUA O TESTE")
        self.assertEqual(self.v(investimento=300000, lucro_mes=90000), "NÃO CABE")

    def test_dois_links_do_mesmo_site_nao_bastam(self):
        ev = [dict(url="https://www.a.com/1", mostra="x"), dict(url="https://a.com/2", mostra="y")]
        self.assertEqual(self.v(evidencias=ev), "VOLTA PARA A PESQUISA")

    def test_link_falso_ou_campo_vazio(self):
        self.assertEqual(self.v(evidencias=[dict(url="ouvi dizer", mostra="x")] * 3), "VOLTA PARA A PESQUISA")
        self.assertEqual(self.v(contra=" "), "VOLTA PARA A PESQUISA")
        self.assertEqual(self.v(lucro_mes="5 mil"), "VOLTA PARA A PESQUISA")


class Comando(unittest.TestCase):
    def test_conta(self):
        s = roda("conta", "--capital", "2000000")
        self.assertIn("R$ 273.000", s); self.assertIn("Não é promessa", s)

    def test_pedido_preenchido(self):
        p = pedido("padaria", "Curitiba", 200000, 8)
        self.assertIn("R$ 200.000", p); self.assertIn("Curitiba", p); self.assertNotIn("{CAPITAL}", p)

    def test_filtro_por_arquivo_e_arquivo_ruim(self):
        with tempfile.TemporaryDirectory() as t:
            f = Path(t) / "o.json"; f.write_text(json.dumps([BOA]))
            self.assertIn("[TESTE PEQUENO]", roda("filtro", str(f), "--capital", "200000"))
            f.write_text("{}")
            with self.assertRaises(SystemExit):
                roda("filtro", str(f), "--capital", "200000")


if __name__ == "__main__":
    unittest.main()
