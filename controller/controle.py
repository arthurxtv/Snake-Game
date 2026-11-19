TECLAS = {
    "up": "cima", "down": "baixo", "left": "esquerda", "right": "direita",
    "w": "cima", "s": "baixo", "a": "esquerda", "d": "direita",
}


class Controle:
    """Controller: traduz teclas e agenda um único passo por vez."""

    def __init__(self, janela, jogo, tela):
        self.janela = janela
        self.jogo = jogo
        self.tela = tela
        self.agendamento = None
        janela.bind("<KeyPress>", self.ao_pressionar)
        janela.protocol("WM_DELETE_WINDOW", self.fechar)
        tela.desenhar(jogo)

    def ao_pressionar(self, evento):
        tecla = evento.keysym.lower()
        if tecla == "return" and self.jogo.situacao in ("pronto", "derrota", "vitoria"):
            self.jogo.reiniciar()
            self.jogo.iniciar()
            self.tela.desenhar(self.jogo)
            self._agendar()
        elif tecla == "space" and self.jogo.situacao in ("jogando", "pausado"):
            self._cancelar()
            self.jogo.alternar_pausa()
            self.tela.desenhar(self.jogo)
            self._agendar()
        elif tecla in TECLAS:
            self.jogo.virar(TECLAS[tecla])

    def _agendar(self):
        if self.jogo.situacao == "jogando" and self.agendamento is None:
            self.agendamento = self.janela.after(self.jogo.intervalo_ms, self._passo)

    def _passo(self):
        self.agendamento = None
        self.jogo.avancar()
        self.tela.desenhar(self.jogo)
        self._agendar()

    def _cancelar(self):
        if self.agendamento is not None:
            self.janela.after_cancel(self.agendamento)
            self.agendamento = None

    def fechar(self):
        self._cancelar()
        self.janela.destroy()
