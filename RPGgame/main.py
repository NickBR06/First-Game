import pygame
from settings import SCREEN_WIDTH, SCREEN_HEIGHT
from game import Game

def main():
    pygame.init()

    # Cria a tela com resolução e flags
    tela = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption("BreathingGame")  # Título da janela

    # Cria o jogo e inicia o loop
    game = Game(tela)
    game.run()

    pygame.quit()  # Encerra o Pygame ao sair

if __name__ == "__main__":
    main()
