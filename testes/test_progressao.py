import unittest

from model.jogo import Jogo


class TesteProgressao(unittest.TestCase):
    def test_pausa_congela_posicao_e_comandos(self):
        jogo = Jogo()
        jogo.iniciar()
        jogo.alternar_pausa()
        antes = jogo.corpo.copy()
        jogo.virar("baixo")
        jogo.avancar()
        self.assertEqual(antes, jogo.corpo)
        jogo.alternar_pausa()
        jogo.avancar()
        self.assertEqual(jogo.direcao, "direita")
        self.assertNotEqual(antes, jogo.corpo)

    def test_velocidade_por_nivel_e_limite(self):
        jogo = Jogo()
        for pontos, nivel, intervalo in [(0, 1, 160), (20, 1, 160), (30, 2, 145),
                                         (150, 6, 85), (180, 6, 85)]:
            with self.subTest(pontos=pontos):
                jogo.pontos = pontos
                self.assertEqual((jogo.nivel, jogo.intervalo_ms), (nivel, intervalo))
