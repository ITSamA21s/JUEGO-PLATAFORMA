import pygame
class Player:
    def __init__(self, posicion_x, posicion_y, ancho, alto, color):
        self.posicion_x = posicion_x
        self.posicion_y = posicion_y
        self.ancho = ancho
        self.alto = alto
        self.color = color
        self.velocidad_x = 5
        self.velocidad_y = 0
        self.vida = 100
        self.suelo = False

    def dibujar(self, pantalla):
        pygame.draw.rect(pantalla, self.color, (self.posicion_x, self.posicion_y, self.ancho, self.alto))

    def mover(self, dx= 0, dy= 0):
        self.posicion_x += dx
        self.posicion_y += dy

    def limitar_pantalla(self, ancho_pantalla, alto_pantalla):
        if self.posicion_x < 0:
            self.posicion_x = 0
        elif self.posicion_x > ancho_pantalla - self.posicion_x:
            self.posicion_x = ancho_pantalla - self.posicion_x
        if self.posicion_y < 0:
            self.posicion_y = 0
        elif self.posicion_y > alto_pantalla -self.alto:
            self.posicion_y = alto_pantalla - self.alto