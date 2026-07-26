import pygame


class Pantallas:
    def __init__(self, ventana):
        self.ventana = ventana
        self.fuente = pygame.font.SysFont(None, 40)
        self.fuente_pequena = pygame.font.SysFont(None, 28)

    def mostrar_inicio(self):
        self.ventana.fill((10, 20, 40))
        titulo = self.fuente.render("Proyecto Plataformas", True, (255, 255, 255))
        subtitulo = self.fuente_pequena.render("Presiona ENTER para jugar", True, (200, 200, 200))
        self.ventana.blit(titulo, (360, 240))
        self.ventana.blit(subtitulo, (440, 300))
        pygame.display.flip()

    def mostrar_game_over(self):
        self.ventana.fill((20, 10, 10))
        titulo = self.fuente.render("Game Over", True, (255, 0, 0))
        texto = self.fuente_pequena.render("Presiona R para volver a jugar o ESC para salir", True, (255, 255, 255))
        self.ventana.blit(titulo, (500, 240))
        self.ventana.blit(texto, (340, 300))
        pygame.display.flip()
