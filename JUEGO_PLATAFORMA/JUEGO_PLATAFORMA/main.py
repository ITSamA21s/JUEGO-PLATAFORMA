import pygame
from player import jugador
from pantallas import Pantallas
from level import crear_nivel


def iniciar_partida(nivel_actual):
    datos = crear_nivel(nivel_actual)
    jugador1 = jugador(datos["spawn"][0], datos["spawn"][1], 50, 50, (255, 0, 0))
    jugador1.vida = 100
    return jugador1, datos


def main():
    pygame.init()
    ventana = pygame.display.set_mode((1280, 720))
    pygame.display.set_caption("Proyecto Plataformas")
    pantallas = Pantallas(ventana)

    estado = "inicio"
    reloj = pygame.time.Clock()
    nivel_actual = 1
    jugador1 = None
    plataformas = []
    enemigos = []
    fondo = (80, 140, 220)
    fin_nivel = 1180

    while True:
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit()
                return

            if estado == "inicio":
                if evento.type == pygame.KEYDOWN and evento.key == pygame.K_RETURN:
                    estado = "jugando"
                    jugador1, datos = iniciar_partida(1)
                    nivel_actual = 1
                    plataformas = datos["plataformas"]
                    enemigos = datos["enemigos"]
                    fondo = datos["fondo"]
                    fin_nivel = datos["fin_nivel"]

            elif estado == "game_over":
                if evento.type == pygame.KEYDOWN:
                    if evento.key == pygame.K_r:
                        estado = "jugando"
                        jugador1, datos = iniciar_partida(1)
                        nivel_actual = 1
                        plataformas = datos["plataformas"]
                        enemigos = datos["enemigos"]
                        fondo = datos["fondo"]
                        fin_nivel = datos["fin_nivel"]
                    elif evento.key == pygame.K_ESCAPE:
                        pygame.quit()
                        return

            elif estado == "jugando":
                if evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1:
                    if jugador1 is None:
                        continue
                    if jugador1.arma_actual == "espada":
                        for enemigo in enemigos:
                            if jugador1.rect().colliderect(enemigo.rect()):
                                jugador1.atacar(enemigo)
                    else:
                        jugador1.disparar_flecha(pygame.mouse.get_pos())

        if estado == "inicio":
            pantallas.mostrar_inicio()
            reloj.tick(60)
            continue

        if estado == "game_over":
            pantallas.mostrar_game_over()
            reloj.tick(60)
            continue

        teclas = pygame.key.get_pressed()
        dx = 0

        if teclas[pygame.K_a] or teclas[pygame.K_LEFT]:
            dx -= jugador1.velocidad_x
        if teclas[pygame.K_d] or teclas[pygame.K_RIGHT]:
            dx += jugador1.velocidad_x
        if teclas[pygame.K_SPACE]:
            jugador1.saltar()
        if teclas[pygame.K_1]:
            jugador1.arma_actual = "espada"
        if teclas[pygame.K_2]:
            jugador1.arma_actual = "arco"

        jugador1.mover(dx, 0)
        jugador1.limitar(1280, 720)
        jugador1.aplicar_gravedad()

        for plataforma in plataformas:
            if jugador1.rect().colliderect(plataforma) and jugador1.velocidad_y >= 0:
                jugador1.posicion_y = plataforma.y - jugador1.altura
                jugador1.velocidad_y = 0
                jugador1.en_suelo = True
                break
        else:
            jugador1.en_suelo = False

        if not jugador1.en_suelo:
            jugador1.aplicar_gravedad()

        tiempo_actual = pygame.time.get_ticks()
        enemigos = [enemigo for enemigo in enemigos if enemigo.vida > 0]

        for enemigo in enemigos:
            if enemigo.nombre == "Ogro":
                enemigo.comportamiento(jugador1)
            elif enemigo.nombre == "Guerrero":
                enemigo.comportamiento(jugador1)
            elif enemigo.nombre == "Mago":
                enemigo.comportamiento(jugador1, tiempo_actual)

            enemigo.aplicar_gravedad(620)

            if jugador1.colisiona_con(enemigo.rect()):
                if tiempo_actual - enemigo.ultimo_ataque >= enemigo.ataque_cooldown:
                    enemigo.atacar(jugador1)
                    enemigo.ultimo_ataque = tiempo_actual

        for flecha in jugador1.flechas[:]:
            for enemigo in enemigos:
                if enemigo.rect().collidepoint(flecha[0], flecha[1]):
                    enemigo.recibir_daño(jugador1.daño_arco)
                    jugador1.flechas.remove(flecha)
                    break

        if jugador1.vida <= 0:
            estado = "game_over"
            continue

        if jugador1.posicion_x >= fin_nivel and not enemigos:
            if nivel_actual < 3:
                nivel_actual += 1
                jugador1, datos = iniciar_partida(nivel_actual)
                plataformas = datos["plataformas"]
                enemigos = datos["enemigos"]
                fondo = datos["fondo"]
                fin_nivel = datos["fin_nivel"]
            else:
                estado = "inicio"
                continue

        ventana.fill(fondo)
        pygame.draw.rect(ventana, (90, 60, 30), pygame.Rect(0, 620, 1280, 100))
        for plataforma in plataformas[1:]:
            pygame.draw.rect(ventana, (40, 180, 60), plataforma)
        for enemigo in enemigos:
            if enemigo.nombre == "Mago":
                enemigo.dibujar_proyectiles(ventana)
            enemigo.dibujar(ventana)

        jugador1.dibujar(ventana)
        jugador1.dibujar_flechas(ventana)

        fuente = pygame.font.SysFont(None, 28)
        texto_vida = fuente.render(f"Vida: {jugador1.vida}", True, (255, 255, 255))
        ventana.blit(texto_vida, (20, 20))

        texto_nivel = fuente.render(f"Nivel: {nivel_actual}", True, (255, 255, 255))
        ventana.blit(texto_nivel, (20, 45))

        for enemigo in enemigos:
            texto_enemigo = fuente.render(f"{enemigo.nombre}: {enemigo.vida}", True, (255, 255, 255))
            ventana.blit(texto_enemigo, (20, 70 + 25 * enemigos.index(enemigo)))

        arma_texto = fuente.render(f"Arma: {jugador1.arma_actual}", True, (255, 255, 255))
        ventana.blit(arma_texto, (20, 650))

        pygame.display.flip()
        reloj.tick(60)


if __name__ == "__main__":
    main()



