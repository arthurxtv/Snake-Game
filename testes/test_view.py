from types import SimpleNamespace
import tkinter as tk
import unittest

from view.tela import Tela


class TesteTela(unittest.TestCase):
    def setUp(self):
        try:
            self.janela = tk.Tk()
        except tk.TclError as erro:
            self.skipTest(f"A interface exige uma sessão gráfica: {erro}")
        self.addCleanup(self.janela.destroy)
        self.janela.withdraw()
        self.tela = Tela(self.janela, 24, 16)
        self.amostra = SimpleNamespace(corpo=[(12, 8), (11, 8), (10, 8)],
                                       comida=(15, 8), direcao="direita",
                                       situacao="jogando", pontos=0, nivel=1)

    def test_desenha_cobra_comida_e_placar(self):
        self.tela.desenhar(self.amostra)
        self.assertEqual(len(self.tela.campo.find_withtag("cobra")), 3)
        self.assertEqual(len(self.tela.campo.find_withtag("comida")), 1)
        self.assertIn("000", self.tela.placar.cget("text"))

    def test_mensagem_de_fim_e_limpeza_no_reinicio(self):
        self.amostra.situacao = "derrota"
        self.tela.desenhar(self.amostra)
        self.assertEqual(self.tela.campo.itemcget("titulo", "text"), "Fim de jogo")
        self.amostra.situacao = "jogando"
        self.tela.desenhar(self.amostra)
        self.assertFalse(self.tela.campo.find_withtag("titulo"))

    def test_mostra_pausa_e_nivel(self):
        self.amostra.situacao = "pausado"
        self.amostra.pontos = 30
        self.amostra.nivel = 2
        self.tela.desenhar(self.amostra)
        self.assertEqual(self.tela.campo.itemcget("titulo", "text"), "Partida pausada")
        self.assertIn("Nível   2", self.tela.placar.cget("text"))
        self.assertIn("030", self.tela.placar.cget("text"))
