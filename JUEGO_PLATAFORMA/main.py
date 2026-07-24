# Importaciones
import pygame

# Configuración
def main():
    pygame.init()
    ventana = pygame.display.set_mode((1280, 720))
    pygame.display.set_caption("Proyecto Plataformas")
    jugando = True
    while jugando:
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                jugando = False
main()
# Inicializar Pygame

# Crear ventana

# Bucle principal
    # Eventos

    # Actualizar

    # Dibujar

# Cerrar Pygame