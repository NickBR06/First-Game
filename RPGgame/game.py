import pygame
from settings import FPS, COLORS, SCREEN_WIDTH, SCREEN_HEIGHT
from player import Player
class Game:


    def __init__(self, tela):
        self.tela = tela
        self.clock = pygame.time.Clock()
        self.running = True
        self.player = Player(x=100,
                                y=100,
                                spritesheet_path=r"C:\Users\tayna\PycharmProjects\RPGgame\Images\Tanjiro_teste.png")

        #Grupo de sprites
        self.all_sprites = pygame.sprite.Group()
        self.all_sprites.add(self.player)

    def run(self):
        while self.running:
            self.handle_event()  # Processa eventos primeiro
            self.update()        # Atualiza a lógica do jogo
            self.draw()          # Desenha na tela
            self.clock.tick(FPS) # Limita FPS

    def handle_event(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False

    def update(self):
        keys = pygame.key.get_pressed()
        self.player.update(keys)# Aqui você adiciona lógica do jogo

    def draw(self):
        self.tela.fill(COLORS['black'])  # Fundo preto
        self.all_sprites.draw(self.tela)
        pygame.display.flip()