import pygame
pygame.init()

pantalla = pygame.display.set_mode((600, 400))
pygame.display.set_caption("Práctica 3 - Disparos")

# NUEVO: cargar sonido del disparo
sonido_disparo = pygame.mixer.Sound("disparo.wav")

x, y = 50, 300
balas = []

# NUEVO: velocidad del disparo
vel_bala = 15

clock = pygame.time.Clock()
running = True

while running:
    clock.tick(30)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        # Al presionar espacio, dispara hacia la derecha
        if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
            # NUEVO: reproducir sonido
            sonido_disparo.play()

            # NUEVO: disparos hacia donde apunte el jugador con flechas
            teclas = pygame.key.get_pressed()
            dir_x = 1 if teclas[pygame.K_RIGHT] else -1 if teclas[pygame.K_LEFT] else 1
            dir_y = -1 if teclas[pygame.K_UP] else 1 if teclas[pygame.K_DOWN] else 0

            # NUEVO: almacenar dirección en la bala
            balas.append({
                "rect": pygame.Rect(x + 40, y + 15, 10, 5),
                "dx": dir_x,
                "dy": dir_y
            })

    # Movimiento de balas
    for bala in balas:
        bala["rect"].x += bala["dx"] * vel_bala
        bala["rect"].y += bala["dy"] * vel_bala

    # Mantener balas dentro de pantalla
    balas = [
        b for b in balas
        if 0 <= b["rect"].x <= 600 and 0 <= b["rect"].y <= 400
    ]

    pantalla.fill((20, 20, 20))

    pygame.draw.rect(pantalla, (0, 255, 0), (x, y, 40, 40))
    for b in balas:
        pygame.draw.rect(pantalla, (255, 0, 0), b["rect"])

    pygame.display.update()

pygame.quit()
