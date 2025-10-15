import sys
import pygame
import random
from pygame.locals import QUIT

pygame.init()
ancho = 300
alto = 500
screen = pygame.display.set_mode((ancho, alto))
fondo = pygame.image.load("images/background.png").convert()
pygame.display.set_caption('Hangry cat!')

comidas_dict = {
    'aji': ['images/aji.png', False],
    'arandanos': ['images/arandanos.png', True],
    'cafe': ['images/cafe.png', False],
    'carne': ['images/carne (1).png', True],
    'chocolate': ['images/chocolate.png', False],
    'huevo': ['images/huevo.png', True],
    'leche': ['images/leche.png', False],
    'limon': ['images/limon.png', False],
    'palta': ['images/palta.png', False],
    'pollo': ['images/pollo.png', True],
    'salmon': ['images/salmon.png', True],
    'sandia': ['images/sandía.png', True],
}

imagen3 = pygame.image.load("images/gameover.png")
gameover = pygame.transform.rotozoom(imagen3, 0, 3)
gameover_rect = gameover.get_rect(center=(ancho / 2, alto / 2))

white = (255, 255, 255)
black = (0, 0, 0)
arial = pygame.font.match_font('Arial')


class Pane:

    def __init__(self, screen):
        self.font = pygame.font.SysFont(arial, 17)
        self.screen = screen

    def addRect(self):
        pygame.draw.rect(self.screen, white, (5, 5, 80, 50))

    def addText(self, texto_puntos, texto_vidas):
        self.screen.blit(self.font.render(texto_puntos, True, black), (10, 15))
        self.screen.blit(self.font.render(texto_vidas, True, black), (10, 35))


class Gato:

    def __init__(self):
        self.x = ancho // 2
        self.y = 405
        self.vidas = 7
        self.puntos = 0
        self.comiendo = False
        self.comiendo_timer = 0

        # Imágenes del gato
        self.boca_cerrada = pygame.transform.rotozoom(
            pygame.image.load("images/mouthclosed.png"), 0, 0.5)
        self.boca_cerrada_rect = self.boca_cerrada.get_rect(midbottom=(self.x,
                                                                       self.y))
        self.boca_abierta = pygame.transform.rotozoom(
            pygame.image.load("images/mouthopen.png"), 0, 0.5)
        self.boca_abierta_rect = self.boca_abierta.get_rect(midbottom=(self.x,
                                                                       self.y))

    def move(self, position):
        self.x = max(0, min(ancho,
                            position[0]))  # Limita la posición en el eje x
        self.boca_cerrada_rect.x = self.x

    def draw(self):
        if self.comiendo:
            screen.blit(self.boca_abierta, self.boca_abierta_rect)
            self.comiendo_timer -= 1
            if self.comiendo_timer <= 0:
                self.comiendo = False
        else:
            screen.blit(self.boca_cerrada, self.boca_cerrada_rect)

    def check_comida(self, comida):
        """Chequea si el gato colisiona y actualiza estado."""
        if self.boca_cerrada_rect.colliderect(comida.rect):
            self.boca_abierta_rect.x = self.x
            self.comiendo = True
            self.comiendo_timer = 10
            if comida.se_come:
                self.puntos += 1
            else:
                self.vidas -= 1
            comida.kill()


class Comida(pygame.sprite.Sprite):

    def __init__(self, se_come, imagen_url):
        super().__init__()
        self.se_come = se_come
        self.imagen = pygame.transform.rotozoom(pygame.image.load(imagen_url),
                                                0, 0.2)
        self.rect = self.imagen.get_rect(
            center=(random.randint(20, ancho - 20), 0))
        self.speed = random.randint(3, 4)

    def move(self):
        """Define el movimiento de la comida en el eje Y."""
        self.rect.y += self.speed
        screen.blit(self.imagen, self.rect)
        if self.rect.y > alto:
            self.kill()


gato = Gato()
pane = Pane(screen)
comidas = pygame.sprite.Group()
encendido = True
game_over = False

while encendido:
    screen.blit(fondo, (0, 0))
    pygame.time.delay(30)
    for event in pygame.event.get():
        if event.type == QUIT:
            encendido = False
            pygame.quit()
            sys.exit()

    if not game_over:
        if gato.vidas <= 0:
            screen.blit(gameover, gameover_rect)
            game_over = True
        else:
            pane.addRect()
            pane.addText("Puntos: " + str(gato.puntos),
                         "Vidas: " + str(gato.vidas))

            # Movimiento del gato
            if event.type == pygame.MOUSEMOTION:
                position = pygame.mouse.get_pos()
                gato.move(position)

            # Generación de comida
            if random.randint(1, 20) == 5:
                comida_key = random.choice(list(comidas_dict.keys()))
                values = comidas_dict.get(comida_key)
                comida = Comida(values[1], values[0])
                comidas.add(comida)

            comidas.update()
            for comida in comidas:
                comida.move()
                gato.check_comida(comida)

            gato.draw()
        pygame.display.flip()
    else:
        screen.blit(gameover, gameover_rect)
        pygame.display.flip()

pygame.quit()
