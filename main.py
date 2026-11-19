import tkinter as tk

from controller.controle import Controle
from model.jogo import Jogo
from view.tela import Tela


def main():
    janela = tk.Tk()
    jogo = Jogo()
    tela = Tela(janela, jogo.colunas, jogo.linhas)
    Controle(janela, jogo, tela)
    janela.mainloop()


if __name__ == "__main__":
    main()
