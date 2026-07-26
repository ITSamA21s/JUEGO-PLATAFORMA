import pygame
import random
from enemy import Ogro, Guerrero, Mago


def _crear_enemigos(posiciones, nivel):
    enemigos = []
    pool = ["Ogro", "Guerrero", "Mago"]

    if nivel == 2:
        pool = ["Guerrero", "Mago", "Ogro"]
    elif nivel == 3:
        pool = ["Guerrero", "Mago"]

    for x, y in posiciones:
        if random.random() < 0.8:
            tipo = random.choice(pool)
            if tipo == "Ogro":
                enemigos.append(Ogro(x, y))
            elif tipo == "Guerrero":
                enemigos.append(Guerrero(x, y))
            else:
                enemigos.append(Mago(x, y))
    return enemigos


def crear_nivel(numero):
    datos_por_nivel = {
        1: {
            "plataformas": [
                pygame.Rect(0, 620, 1280, 100),
                pygame.Rect(180, 520, 180, 20),
                pygame.Rect(430, 440, 180, 20),
                pygame.Rect(700, 360, 180, 20),
                pygame.Rect(980, 440, 180, 20),
                pygame.Rect(1120, 300, 140, 20),
            ],
            "enemigos": [
                (350, 540), (650, 540), (900, 540), (500, 360), (850, 360), (1100, 540)
            ],
            "fondo": (80, 140, 220),
            "spawn": (100, 100),
            "fin_nivel": 1180,
        },
        2: {
            "plataformas": [
                pygame.Rect(0, 620, 1280, 100),
                pygame.Rect(120, 540, 180, 20),
                pygame.Rect(360, 470, 180, 20),
                pygame.Rect(620, 390, 180, 20),
                pygame.Rect(900, 470, 180, 20),
                pygame.Rect(1120, 360, 140, 20),
            ],
            "enemigos": [
                (220, 500), (470, 430), (760, 350), (1020, 430), (1130, 320)
            ],
            "fondo": (25, 70, 120),
            "spawn": (100, 100),
            "fin_nivel": 1180,
        },
        3: {
            "plataformas": [
                pygame.Rect(0, 620, 1280, 100),
                pygame.Rect(140, 530, 170, 20),
                pygame.Rect(400, 455, 170, 20),
                pygame.Rect(660, 380, 170, 20),
                pygame.Rect(940, 455, 170, 20),
                pygame.Rect(1160, 300, 120, 20),
            ],
            "enemigos": [
                (250, 500), (520, 420), (770, 340), (1040, 420), (1160, 260)
            ],
            "fondo": (40, 110, 60),
            "spawn": (100, 100),
            "fin_nivel": 1180,
        },
    }

    datos = datos_por_nivel[numero]
    datos = datos.copy()
    datos["enemigos"] = _crear_enemigos(datos["enemigos"], numero)
    return datos
