import pygame


class Enemigo:
    def __init__(self, posicion_x, posicion_y, altura, ancho, color, nombre):
        self.posicion_x = posicion_x
        self.posicion_y = posicion_y
        self.altura = altura
        self.ancho = ancho
        self.color = color
        self.nombre = nombre
        self.vida = 100
        self.daño = 10
        self.ultimo_ataque = 0
        self.ataque_cooldown = 800
        self.velocidad_x = 1
        self.velocidad_y = 0
        self.gravedad = 0.5
        self.en_suelo = False

    def dibujar(self, ventana):
        pygame.draw.rect(
            ventana,
            self.color,
            (self.posicion_x, self.posicion_y, self.ancho, self.altura),
        )

    def rect(self):
        return pygame.Rect(self.posicion_x, self.posicion_y, self.ancho, self.altura)

    def get_daño(self):
        return self.daño

    def atacar(self, jugador):
        jugador.recibir_daño(self.get_daño())
        return self.get_daño()

    def recibir_daño(self, cantidad):
        self.vida -= cantidad
        return self.vida

    def aplicar_gravedad(self, suelo_y=620):
        self.velocidad_y += self.gravedad
        self.posicion_y += self.velocidad_y
        if self.posicion_y + self.altura >= suelo_y:
            self.posicion_y = suelo_y - self.altura
            self.velocidad_y = 0
            self.en_suelo = True

    def mover_hacia(self, jugador, velocidad=1):
        if jugador.posicion_x < self.posicion_x:
            self.posicion_x -= velocidad
        elif jugador.posicion_x > self.posicion_x:
            self.posicion_x += velocidad


class Ogro(Enemigo):
    def __init__(self, posicion_x, posicion_y, altura=60, ancho=60, color=(120, 60, 20)):
        super().__init__(posicion_x, posicion_y, altura, ancho, color, "Ogro")
        self.vida = 140
        self.daño = 18
        self.ataque_cooldown = 1100
        self.velocidad_x = 2

    def comportamiento(self, jugador):
        if abs(jugador.posicion_x - self.posicion_x) < 220:
            self.mover_hacia(jugador, self.velocidad_x)


class Guerrero(Enemigo):
    def __init__(self, posicion_x, posicion_y, altura=50, ancho=50, color=(80, 80, 80)):
        super().__init__(posicion_x, posicion_y, altura, ancho, color, "Guerrero")
        self.vida = 180
        self.daño = 14
        self.ataque_cooldown = 1400
        self.velocidad_x = 1.2

    def comportamiento(self, jugador):
        if abs(jugador.posicion_x - self.posicion_x) < 280:
            self.mover_hacia(jugador, self.velocidad_x)


class Mago(Enemigo):
    def __init__(self, posicion_x, posicion_y, altura=45, ancho=45, color=(70, 70, 180)):
        super().__init__(posicion_x, posicion_y, altura, ancho, color, "Mago")
        self.vida = 80
        self.daño = 12
        self.ataque_cooldown = 900
        self.velocidad_x = 1
        self.proyectiles = []
        self.ultimo_disparo = 0

    def atacar(self, jugador):
        jugador.recibir_daño(self.get_daño())
        return self.get_daño()

    def comportamiento(self, jugador, tiempo_actual):
        distancia = jugador.posicion_x - self.posicion_x
        if abs(distancia) < 220:
            if distancia < 0:
                self.posicion_x -= self.velocidad_x
            else:
                self.posicion_x += self.velocidad_x
        elif abs(distancia) > 320:
            if distancia < 0:
                self.posicion_x -= self.velocidad_x
            else:
                self.posicion_x += self.velocidad_x

        if tiempo_actual - self.ultimo_disparo >= 1200:
            direccion = -1 if jugador.posicion_x < self.posicion_x else 1
            self.proyectiles.append([self.posicion_x + self.ancho // 2, self.posicion_y + self.altura // 2, direccion * 8, 0])
            self.ultimo_disparo = tiempo_actual

    def dibujar_proyectiles(self, ventana):
        for proj in self.proyectiles[:]:
            pygame.draw.circle(ventana, (255, 80, 0), (proj[0], proj[1]), 8)
            proj[0] += proj[2]
            proj[1] += proj[3]
            if proj[0] < -50 or proj[0] > 1330:
                self.proyectiles.remove(proj)
