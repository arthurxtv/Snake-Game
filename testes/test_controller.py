from types import SimpleNamespace
from unittest import TestCase
from unittest.mock import Mock

from controller.controle import Controle


class TesteControle(TestCase):
    def setUp(self):
        self.janela = Mock()
        self.janela.after.return_value = "passo1"
        self.jogo = Mock(situacao="pronto", intervalo_ms=160)
        self.jogo.iniciar.side_effect = lambda: setattr(self.jogo, "situacao", "jogando")
        self.tela = Mock()
        self.controle = Controle(self.janela, self.jogo, self.tela)

    def tecla(self, nome):
        self.controle.ao_pressionar(SimpleNamespace(keysym=nome))

    def test_enter_so_cria_um_temporizador(self):
        self.tecla("Return")
        self.tecla("Return")
        self.janela.after.assert_called_once_with(160, self.controle._passo)

    def test_seta_e_traducao_da_direcao(self):
        self.tecla("Up")
        self.jogo.virar.assert_called_once_with("cima")

    def test_fim_da_partida_interrompe_o_ciclo(self):
        self.tecla("Return")
        self.jogo.avancar.side_effect = lambda: setattr(self.jogo, "situacao", "derrota")
        self.controle._passo()
        self.jogo.avancar.assert_called_once()
        self.tela.desenhar.assert_called_with(self.jogo)
        self.assertEqual(self.janela.after.call_count, 1)
        self.assertIsNone(self.controle.agendamento)

    def test_fechar_cancela_passo_pendente(self):
        self.tecla("Return")
        self.controle.fechar()
        self.janela.after_cancel.assert_called_once_with("passo1")
        self.janela.destroy.assert_called_once()

    def test_wasd_aceita_maiusculas(self):
        self.tecla("A")
        self.jogo.virar.assert_called_once_with("esquerda")

    def test_pausa_cancela_e_retomada_reagenda(self):
        self.tecla("Return")
        self.jogo.alternar_pausa.side_effect = lambda: setattr(self.jogo, "situacao", "pausado")
        self.tecla("space")
        self.assertIsNone(self.controle.agendamento)
        self.janela.after_cancel.assert_called_once_with("passo1")
        self.jogo.alternar_pausa.side_effect = lambda: setattr(self.jogo, "situacao", "jogando")
        self.tecla("space")
        self.assertEqual(self.janela.after.call_count, 2)
