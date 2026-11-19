# Snake Game

Trabalho prático de Tecnologias Emergentes do Grupo 9 do Curso Técnico em Informática do CEFET-MG, Campus Contagem.

## Justificativa

Escolhemos o jogo da cobrinha para estudar como um comando do teclado se transforma em uma mudança na tela. Quando a cabeça alcança uma fruta, a cobra cresce e o placar aumenta. O padrão MVC permite implementar e testar separadamente as regras da partida, a interface e os controles.

## Como executar

Em um computador com Python 3 e suporte a Tk, abra o terminal na raiz do repositório e execute:

```bash
python main.py
```

No Windows, também é possível usar `py main.py`. Para verificar se o Tk está disponível, execute `python -m tkinter`. O jogo usa apenas módulos da biblioteca padrão do Python.

| Tecla | Ação |
| --- | --- |
| Enter | Iniciar ou jogar novamente após o fim da partida |
| Setas ou WASD | Mudar de direção |
| Espaço | Pausar ou continuar |

Cada fruta acrescenta um segmento e vale 10 pontos. A velocidade aumenta a cada 30 pontos até o nível 6. A partida termina quando a cobra bate na parede ou no próprio corpo. O jogador vence ao preencher o tabuleiro.

## Organização do código

| Arquivo | Responsabilidade |
| --- | --- |
| [model/jogo.py](model/jogo.py) | Mantém a posição da cobra e da fruta, calcula o movimento e verifica pontuação, colisões e vitória. |
| [view/tela.py](view/tela.py) | Desenha o tabuleiro, o placar e as mensagens usando `tkinter`. |
| [controller/controle.py](controller/controle.py) | Interpreta as teclas e agenda o próximo passo da partida. |
| [main.py](main.py) | Cria os objetos das três camadas e inicia a aplicação. |

## Testes

Na raiz do projeto, execute:

```bash
python -m unittest discover -s testes -v
```

Os testes da interface precisam de uma sessão gráfica. Os demais verificam as regras e os controles sem abrir uma janela.

## Referências

- [MVC — MDN Web Docs](https://developer.mozilla.org/en-US/docs/Glossary/MVC)
- [tkinter — Documentação do Python](https://docs.python.org/pt-br/3/library/tkinter.html)
- [random — Documentação do Python](https://docs.python.org/pt-br/3/library/random.html)
- [unittest — Documentação do Python](https://docs.python.org/pt-br/3/library/unittest.html)
