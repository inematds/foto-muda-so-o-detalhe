import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import pedido_foto as pf  # noqa: E402


class TestPedido(unittest.TestCase):
    def test_troca_simples_mantem_o_resto(self):
        t = pf.montar("o casaco azul de bolinhas", muda="estampa de vaquinha")
        self.assertIn("mexa só neste pedaço: o casaco azul de bolinhas", t)
        self.assertIn("estampa de vaquinha", t)
        self.assertIn("o rosto", t)
        self.assertIn("Não mude mais nada", t)

    def test_cor_normalizada(self):
        self.assertEqual(pf.normaliza_cor("facc15"), "#FACC15")
        self.assertEqual(pf.normaliza_cor("#fc1"), "#FFCC11")
        self.assertIn("#FACC15", pf.montar("a faixa", cor="#facc15"))

    def test_cor_invalida(self):
        for ruim in ("amarelo", "#12345", "#GGGGGG", ""):
            with self.assertRaises(ValueError):
                pf.normaliza_cor(ruim)

    def test_fonte_e_recorte(self):
        t = pf.montar("o título", fonte="Montserrat", recorte=True)
        self.assertIn("fonte Montserrat", t)
        self.assertIn("sem mudar o texto escrito", t)
        self.assertIn("fundo transparente", t)

    def test_manter_personalizado(self):
        t = pf.montar("a blusa", muda="vermelha", manter=["o colar", "o sorriso"])
        self.assertIn("Mantenha igual: o colar, o sorriso.", t)

    def test_exige_alvo_e_mudanca(self):
        with self.assertRaises(ValueError):
            pf.montar("", muda="x")
        with self.assertRaises(ValueError):
            pf.montar("a blusa")

    def test_cli_codigos_de_saida(self):
        self.assertEqual(pf.main(["--alvo", "a blusa", "--muda", "verde"]), 0)
        self.assertEqual(pf.main(["--alvo", "a blusa", "--cor", "verde"]), 2)
        self.assertEqual(pf.main(["--muda", "verde"]), 2)
        self.assertEqual(pf.main(["--conferir"]), 0)


if __name__ == "__main__":
    unittest.main()
