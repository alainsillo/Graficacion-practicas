import pygame
pygame.init()

pantalla = pygame.display.set_mode((600, 400))
pygame.display.set_caption("Práctica 2 - Saltos")

x, y = 300, 300
vel_y = 0
gravedad = 1
en_suelo = True
saltos_realizados = 0      # NUEVO: contador para doble salto
max_saltos = 2             # NUEVO: máximo de saltos consecutivos

fuerza_salto = -18         # NUEVO: fuerza del salto modificada

clock = pygame.time.Clock()
running = True

SUELO_Y = 300              # NUEVO: altura del suelo visible

while running:
    clock.tick(30)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    teclas = pygame.key.get_pressed()

    # NUEVO: doble salto + fuerza modificada
    if teclas[pygame.K_SPACE]:
        if saltos_realizados < max_saltos:
            vel_y = fuerza_salto
            saltos_realizados += 1
            en_suelo = False

    # Física
    y += vel_y
    vel_y += gravedad

    # Colisión con el suelo
    if y >= SUELO_Y:
        y = SUELO_Y
        vel_y = 0
        en_suelo = True
        saltos_realizados = 0  # NUEVO: reset al tocar suelo

    pantalla.fill((50, 50, 100))

    # NUEVO: dibujar suelo visible
    pygame.draw.rect(pantalla, (100, 250, 100), (0, SUELO_Y + 40, 600, 40))

    pygame.draw.rect(pantalla, (255, 255, 0), (x, y, 40, 40))
    pygame.display.update()

pygame.quit()
