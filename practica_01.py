import pygame

pygame.init()
pantalla = pygame.display.set_mode((600, 400))
pygame.display.set_caption("Práctica 1 - Movimiento básico")

x, y = 300, 200
vel = 5
clock = pygame.time.Clock()
running = True

ANCHO, ALTO = 600, 400
TAM = 40

color_personaje = (255, 120, 80)   # NUEVO: se cambió el color del personaje

while running:
    clock.tick(30)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    teclas = pygame.key.get_pressed()

    # NUEVO: aumento de velocidad si se presiona SHIFT
    velocidad_actual = vel
    if teclas[pygame.K_LSHIFT] or teclas[pygame.K_RSHIFT]:
        velocidad_actual = vel * 2

    # Movimiento
    if teclas[pygame.K_LEFT]:
        x -= velocidad_actual
    if teclas[pygame.K_RIGHT]:
        x += velocidad_actual
    if teclas[pygame.K_UP]:
        y -= velocidad_actual
    if teclas[pygame.K_DOWN]:
        y += velocidad_actual

    # NUEVO: evitar que salga de la pantalla
    if x < 0:
        x = 0
    if x > ANCHO - TAM:
        x = ANCHO - TAM
    if y < 0:
        y = 0
    if y > ALTO - TAM:
        y = ALTO - TAM

    pantalla.fill((30, 30, 30))
    pygame.draw.rect(pantalla, color_personaje, (x, y, TAM, TAM))
    pygame.display.update()

pygame.quit()
