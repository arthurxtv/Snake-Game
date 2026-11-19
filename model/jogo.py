from random import choice


DESLOCAMENTOS = {
    "direita": (1, 0),
    "esquerda": (-1, 0),
    "cima": (0, -1),
    "baixo": (0, 1),
}


class Jogo:
    """Model do Snake. Todas as posições usam (coluna, linha)."""

    def __init__(self, colunas=24, linhas=16):
        if colunas < 5 or linhas < 2:
            raise ValueError("O tabuleiro precisa de pelo menos 5 colunas e 2 linhas.")
        self.colunas = colunas
        self.linhas = linhas
        self.reiniciar()

    def reiniciar(self):
        x, y = self.colunas // 2, self.linhas // 2
        self.corpo = [(x, y), (x - 1, y), (x - 2, y)]
        self.direcao = "direita"
        self._proxima_direcao = self.direcao
        self.comida = (min(x + 3, self.colunas - 1), y)
        self.pontos = 0
        self.situacao = "pronto"

    def iniciar(self):
        if self.situacao == "pronto":
            self.situacao = "jogando"

    def alternar_pausa(self):
        if self.situacao == "jogando":
            self.situacao = "pausado"
        elif self.situacao == "pausado":
            self.situacao = "jogando"

    @property
    def nivel(self):
        return min(1 + self.pontos // 30, 6)

    @property
    def intervalo_ms(self):
        return 160 - 15 * (self.nivel - 1)

    def virar(self, direcao):
        if self.situacao != "jogando" or direcao not in DESLOCAMENTOS:
            return
        # Aceita uma curva por passo e impede a inversão sobre o pescoço.
        if self._proxima_direcao != self.direcao:
            return
        dx, dy = DESLOCAMENTOS[self.direcao]
        if DESLOCAMENTOS[direcao] != (-dx, -dy):
            self._proxima_direcao = direcao

    def avancar(self):
        if self.situacao != "jogando":
            return
        self.direcao = self._proxima_direcao
        dx, dy = DESLOCAMENTOS[self.direcao]
        x, y = self.corpo[0]
        cabeca = (x + dx, y + dy)
        comeu = cabeca == self.comida

        # Em um passo sem comida, a cauda libera a última casa.
        obstaculos = self.corpo if comeu else self.corpo[:-1]
        dentro = 0 <= cabeca[0] < self.colunas and 0 <= cabeca[1] < self.linhas
        if not dentro or cabeca in obstaculos:
            self.situacao = "derrota"
            return

        self.corpo.insert(0, cabeca)
        if not comeu:
            self.corpo.pop()
            return
        self.pontos += 10
        self._sortear_comida()

    def _sortear_comida(self):
        ocupadas = set(self.corpo)
        livres = [
            (x, y)
            for y in range(self.linhas)
            for x in range(self.colunas)
            if (x, y) not in ocupadas
        ]
        if livres:
            self.comida = choice(livres)
        else:
            self.comida = None
            self.situacao = "vitoria"
