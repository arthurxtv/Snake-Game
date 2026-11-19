import unittest

from model.jogo import Jogo


class TesteJogo(unittest.TestCase):
    def setUp(self):
        self.jogo = Jogo()
        self.jogo.iniciar()

    def test_crescimento_e_pontos(self):
        for _ in range(3):
            self.jogo.avancar()
        self.assertEqual(len(self.jogo.corpo), 4)
        self.assertEqual(self.jogo.pontos, 10)
        self.assertNotIn(self.jogo.comida, self.jogo.corpo)

    def test_curva_sem_inversao_ou_duas_mudancas_no_mesmo_passo(self):
        self.jogo.virar("esquerda")
        self.jogo.avancar()
        self.assertEqual(self.jogo.direcao, "direita")
        self.jogo.virar("cima")
        self.jogo.virar("esquerda")
        self.jogo.avancar()
        self.assertEqual(self.jogo.direcao, "cima")

    def test_colisao_com_parede(self):
        for _ in range(self.jogo.colunas):
            self.jogo.avancar()
        self.assertEqual(self.jogo.situacao, "derrota")

    def test_colisao_com_corpo(self):
        self.jogo.corpo = [(2, 2), (2, 3), (3, 3), (3, 2), (4, 2)]
        self.jogo.avancar()
        self.assertEqual(self.jogo.situacao, "derrota")

    def test_pode_entrar_na_casa_que_a_cauda_libera(self):
        self.jogo.corpo = [(2, 2), (2, 3), (3, 3), (3, 2)]
        self.jogo.avancar()
        self.assertEqual(self.jogo.situacao, "jogando")
        self.assertEqual(self.jogo.corpo[0], (3, 2))

    def test_ultima_comida_completa_o_tabuleiro(self):
        jogo = Jogo(5, 2)
        jogo.iniciar()
        jogo.corpo = [(3, 0), (2, 0), (1, 0), (0, 0), (0, 1),
                      (1, 1), (2, 1), (3, 1), (4, 1)]
        jogo.comida = (4, 0)
        jogo.avancar()
        self.assertEqual(jogo.situacao, "vitoria")
        self.assertEqual(len(jogo.corpo), 10)
        self.assertIsNone(jogo.comida)

    def test_reinicio_restaura_a_partida(self):
        self.jogo.avancar()
        self.jogo.reiniciar()
        self.assertEqual(self.jogo.situacao, "pronto")
        self.assertEqual(self.jogo.pontos, 0)
        self.assertEqual(len(self.jogo.corpo), 3)
