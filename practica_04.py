import pygame
import random  # NUEVO: para posiciones aleatorias
pygame.init()

pantalla = pygame.display.set_mode((600, 400))
pygame.display.set_caption("Práctica 4 - Colisiones")

jugador = pygame.Rect(50, 300, 40, 40)
balas = []
enemigos = [pygame.Rect(500, 300, 40, 40)]

# NUEVO: contador de puntos
puntos = 0

# NUEVO: configuración de fuente para mostrar puntuación
fuente = pygame.font.SysFont(None, 36)

clock = pygame.time.Clock()
running = True

while running:
    clock.tick(30)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
            balas.append(pygame.Rect(jugador.x + 40, jugador.y + 15, 10, 5))

    # Movimiento de balas
    for b in balas:
        b.x += 10
    balas = [b for b in balas if b.x < 600]

    # Colisiones
    for b in balas[:]:
        for e in enemigos[:]:
            if b.colliderect(e):
                balas.remove(b)
                enemigos.remove(e)

                # NUEVO: sumar puntos
                puntos += 1

                # NUEVO: crear enemigo nuevo en posición aleatoria
                nueva_x = random.randint(400, 560)
                nueva_y = random.randint(0, 360)
                enemigos.append(pygame.Rect(nueva_x, nueva_y, 40, 40))

    pantalla.fill((0, 0, 0))

    # Jugador
    pygame.draw.rect(pantalla, (0, 255, 0), jugador)

    # Balas
    for b in balas:
        pygame.draw.rect(pantalla, (255, 255, 0), b)

    # Enemigos
    for e in enemigos:
        pygame.draw.rect(pantalla, (255, 0, 0), e)

    # NUEVO: mostrar puntuación en pantalla
    texto_puntos = fuente.render(f"Puntos: {puntos}", True, (255, 255, 255))
    pantalla.blit(texto_puntos, (10, 10))

    pygame.display.update()

pygame.quit()
