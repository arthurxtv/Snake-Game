import tkinter as tk


FUNDO = "#10251e"
CAMPO = "#172f25"
GRADE = "#284536"
TEXTO = "#f4f4df"
VERDE = "#d2ef78"
COBRA = "#a9cd62"
FRUTA = "#ff805f"


class Tela:
    """View: lê o estado da partida e desenha a janela."""

    CELULA = 24

    def __init__(self, janela, colunas, linhas):
        self.colunas = colunas
        self.linhas = linhas
        self.largura = colunas * self.CELULA
        self.altura = linhas * self.CELULA
        janela.title("Snake Game")
        janela.resizable(False, False)
        janela.configure(bg=FUNDO)

        cabecalho = tk.Frame(janela, bg=FUNDO)
        cabecalho.pack(fill="x", padx=20, pady=(14, 10))
        tk.Label(cabecalho, text="Snake Game", font=("Arial", -28, "bold"),
                 bg=FUNDO, fg=TEXTO).pack(side="left")
        self.placar = tk.Label(cabecalho, font=("Arial", -17, "bold"),
                               bg=FUNDO, fg=VERDE)
        self.placar.pack(side="right")

        self.campo = tk.Canvas(janela, width=self.largura, height=self.altura,
                               bg=CAMPO, highlightthickness=0)
        self.campo.pack(padx=20)
        self.ajuda = tk.Label(janela, text="Setas ou WASD para mover    ·    Espaço para pausar    ·    Enter para jogar",
                              font=("Arial", -14), bg=FUNDO, fg=TEXTO)
        self.ajuda.pack(pady=(10, 14))

        for x in range(0, self.largura, self.CELULA):
            self.campo.create_line(x, 0, x, self.altura, fill=GRADE)
        for y in range(0, self.altura, self.CELULA):
            self.campo.create_line(0, y, self.largura, y, fill=GRADE)

    def _limites(self, posicao, margem):
        coluna, linha = posicao
        x = coluna * self.CELULA
        y = linha * self.CELULA
        return x + margem, y + margem, x + self.CELULA - margem, y + self.CELULA - margem

    def desenhar(self, jogo):
        self.campo.delete("pecas")
        self.placar.config(text=f"Nível   {jogo.nivel}       Pontos   {jogo.pontos:03d}")
        if jogo.comida is not None:
            x, y, direita, base = self._limites(jogo.comida, 4)
            self.campo.create_oval(x, y+2, direita, base, fill=FRUTA,
                                   outline="", tags=("pecas", "comida"))
            self.campo.create_line(x+8, y+3, x+12, y-1, width=3,
                                   fill=VERDE, tags="pecas")
        for indice, posicao in enumerate(jogo.corpo):
            cor = VERDE if indice == 0 else COBRA
            x, y, direita, base = self._limites(posicao, 1)
            self.campo.create_rectangle(x, y, direita, base, fill=cor,
                                        outline="", tags=("pecas", "cobra"))
        self._desenhar_olhos(jogo.corpo[0], jogo.direcao)

        mensagens = {
            "pronto": ("Pronto para jogar?", "Pressione Enter para começar"),
            "pausado": ("Partida pausada", "Pressione Espaço para continuar"),
            "derrota": ("Fim de jogo", "Pressione Enter para jogar novamente"),
            "vitoria": ("Tabuleiro completo!", "Pressione Enter para jogar novamente"),
        }
        if jogo.situacao in mensagens:
            self._mostrar_mensagem(*mensagens[jogo.situacao])

    def _desenhar_olhos(self, cabeca, direcao):
        olhos = {
            "direita": [(15, 5), (15, 15)], "esquerda": [(5, 5), (5, 15)],
            "cima": [(5, 5), (15, 5)], "baixo": [(5, 15), (15, 15)],
        }
        for dx, dy in olhos[direcao]:
            x = cabeca[0] * self.CELULA + dx
            y = cabeca[1] * self.CELULA + dy
            self.campo.create_oval(x, y, x+4, y+4, fill=FUNDO, outline="", tags="pecas")

    def _mostrar_mensagem(self, titulo, instrucao):
        x, y = self.largura / 2, self.altura / 2
        self.campo.create_rectangle(x-165, y-48, x+165, y+48, fill=FUNDO,
                                    outline=COBRA, tags="pecas")
        self.campo.create_text(x, y-12, text=titulo, fill=TEXTO,
                               font=("Arial", -25, "bold"), tags=("pecas", "titulo"))
        self.campo.create_text(x, y+20, text=instrucao, fill=VERDE,
                               font=("Arial", -15), tags="pecas")
