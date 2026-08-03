import pygame
from player import Player
pygame.init()       # INICIALIZAR PYGAME
pantalla = pygame.display.set_mode((1280, 720))      #CREAR PANTALLA
reloj = pygame.time.Clock()     # CREAR RELOJ

iniciar = True
player = Player(100, 100, 50, 50, (255, 0, 0))    # CREAR PERSONAJE

while iniciar:
    for evento in pygame.event.get(): #HACER FOR EN EVENTOS
        if evento.type == pygame.QUIT:  #CERRAR PANTALLA
            iniciar = False
    
# MOVER AL PERSONAJE
#   //////////////////////////////////
    keys = pygame.key.get_pressed()
    dx = 0
    if keys[pygame.K_LEFT] or keys[pygame.K_a]:
        dx -= player.velocidad_x
    if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
        dx += player.velocidad_x
    if keys[pygame.K_UP] or keys[pygame.K_w]:
        print("Arriba")
    if keys[pygame.K_DOWN] or keys[pygame.K_s]:
        print("Abajo")
    player.mover(dx)  # MOVER PERSONAJE
    pantalla.fill((0,0,0))
    player.dibujar(pantalla) # DIBUAR PERSONAJE
    pygame.display.flip()  #ACTUALIZAR PANTALLA
    reloj.tick(60) #REGULAR FPS
pygame.quit()   #CERRAR PYGAME
