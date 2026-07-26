import pygame


class jugador:
    def __init__(self, posicion_x, posicion_y, altura, ancho, color):
        self.posicion_x = posicion_x
        self.posicion_y = posicion_y
        self.color = color

        self.altura = altura
        self.ancho = ancho

        self.velocidad_x = 5
        self.velocidad_y = 0
        self.gravedad = 0.6
        self.en_suelo = False

        self.vida = 100
        self.suelo = True
        self.ultimo_ataque = 0
        self.daño_espada = 25
        self.daño_arco = 20
        self.flechas = []
        self.arma_actual = "espada"

    def dibujar(self, ventana):
        pygame.draw.rect(
            ventana,
            self.color,
            (self.posicion_x, self.posicion_y, self.ancho, self.altura),
        )

    def mover(self, dx=0, dy=0):
        self.posicion_x += dx
        self.posicion_y += dy

    def limitar(self, ancho_ventana, alto_ventana):
        self.posicion_x = max(0, min(self.posicion_x, ancho_ventana - self.ancho))
        self.posicion_y = max(0, min(self.posicion_y, alto_ventana - self.altura))

    def rect(self):
        return pygame.Rect(self.posicion_x, self.posicion_y, self.ancho, self.altura)

    def colisiona_con(self, rectangulo):
        return self.rect().colliderect(rectangulo)

    def recibir_daño(self, cantidad):
        self.vida -= cantidad
        self.vida = max(0, self.vida)

    def saltar(self):
        if self.en_suelo:
            self.velocidad_y = -11
            self.en_suelo = False

    def aplicar_gravedad(self):
        self.velocidad_y += self.gravedad
        self.posicion_y += self.velocidad_y

    def manejar_colision_suelo(self, suelo):
        if self.rect().colliderect(suelo):
            self.posicion_y = suelo.y - self.altura
            self.velocidad_y = 0
            self.en_suelo = True
        elif self.posicion_y + self.altura < 720:
            self.en_suelo = False

    def atacar(self, enemigo):
        if self.arma_actual == "arco":
            enemigo.recibir_daño(self.daño_arco)
        else:
            enemigo.recibir_daño(self.daño_espada)

    def cambiar_arma(self):
        self.arma_actual = "arco" if self.arma_actual == "espada" else "espada"

    def disparar_flecha(self, mouse_pos):
        self.flechas.append([self.posicion_x + self.ancho // 2, self.posicion_y + self.altura // 2, mouse_pos[0], mouse_pos[1]])

    def dibujar_flechas(self, ventana):
        for flecha in self.flechas[:]:
            pygame.draw.line(ventana, (120, 80, 40), (flecha[0], flecha[1]), (flecha[2], flecha[3]), 3)
            dx = flecha[2] - flecha[0]
            dy = flecha[3] - flecha[1]
            distancia = max(1, (dx * dx + dy * dy) ** 0.5)
            flecha[0] += dx / distancia * 12
            flecha[1] += dy / distancia * 12
            if flecha[0] < -50 or flecha[0] > 1330 or flecha[1] < -50 or flecha[1] > 770:
                self.flechas.remove(flecha)