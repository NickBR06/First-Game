import pygame


class Player(pygame.sprite.Sprite):
    def __init__(self,x, y, spritesheet_path):
        """Inicindo o jogador
        x: Posicao inicial eixo x
        Posiciao inicial eixo y
        spritesheet_path: Path da imagem do spritesheet"""


        super().__init__()
        self.x = x
        self.y = y
        self.speed = 3

        self.frame_width = 48
        self.frame_height = 64

        self.frame = pygame.image.load(spritesheet_path).convert_alpha()

        self.image = self.frame
        self.rect = self.image.get_rect(topleft=(self.x, self.y))

    def update(self, keys):
        dx, dy = 0,0
        if keys[pygame.K_w]: #cima
            dy = -self.speed
        elif keys[pygame.K_s]: #baixo
            dy = self.speed

        if keys[pygame.K_a]: #esquerda
            dx = -self.speed

        elif keys[pygame.K_d]: #direita
            dx =  self.speed

        if dx != 0 and dy != 0:
            dx *= 0.7071
            dy *= 0.7071

        self.x += dx
        self.y += dy
        self.rect.topleft = (self.x, self.y)

    """
    def draw(self, tela):
        
        Ajusta os elementos nas camadas
        
        tela.all_sprites.draw(tela)
    """
