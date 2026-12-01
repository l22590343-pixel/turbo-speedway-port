import math
import sys

import pygame

# --- CONFIGURACIÓN ---
pygame.init()
ANCHO, ALTO = 800, 600
pantalla = pygame.display.set_mode((ANCHO, ALTO))
pygame.display.set_caption("Turbo Speedway - Port en Python (Vista Cenital)")

# Colores
GRIS_PISTA = (100, 100, 100)
VERDE_CESPED = (34, 139, 34)
BLANCO = (255, 255, 255)
ROJO_COCHE = (200, 0, 0)
NEGRO = (0, 0, 0)
AMARILLO = (255, 215, 0)

# Variables del coche
coche_x = ANCHO // 2
coche_y = ALTO // 2
velocidad = 0
velocidad_max = 8
angulo = 0

# Tiempo
tiempo_inicio = pygame.time.get_ticks()
tiempo_limite = 60000

reloj = pygame.time.Clock()

# --- RECURSOS (se crean UNA sola vez) ---
# Varias fuentes de respaldo: Arial casi nunca existe en Linux.
fuente = pygame.font.SysFont("dejavusans,liberationsans,arial", 30, bold=True)

pista_rect = pygame.Rect(100, 100, ANCHO - 200, ALTO - 200)

# Fondo estático pre-renderizado
fondo = pygame.Surface((ANCHO, ALTO)).convert()
fondo.fill(VERDE_CESPED)
pygame.draw.rect(fondo, GRIS_PISTA, pista_rect)
pygame.draw.rect(fondo, BLANCO, pista_rect, 5)


def crear_coche():
    surf = pygame.Surface((30, 50), pygame.SRCALPHA)
    pygame.draw.rect(surf, ROJO_COCHE, (5, 5, 20, 40))   # Cuerpo
    pygame.draw.rect(surf, NEGRO, (8, 10, 14, 10))       # Parabrisas
    pygame.draw.rect(surf, NEGRO, (0, 10, 6, 15))        # Ruedas
    pygame.draw.rect(surf, NEGRO, (24, 10, 6, 15))
    pygame.draw.rect(surf, NEGRO, (0, 30, 6, 15))
    pygame.draw.rect(surf, NEGRO, (24, 30, 6, 15))
    return surf.convert_alpha()


COCHE_SURF = crear_coche()


def dibujar_coche(x, y, angulo):
    coche_rotado = pygame.transform.rotate(COCHE_SURF, angulo)
    rect = coche_rotado.get_rect(center=(x, y))
    pantalla.blit(coche_rotado, rect.topleft)


# Texto estático y caché de texto dinámico
texto_record = fuente.render("REKORD: 00:00", True, AMARILLO)
cache_vel = (None, None)      # (valor, superficie)
cache_tiempo = (None, None)


# --- BUCLE PRINCIPAL ---
while True:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    # Tiempo
    tiempo_actual = pygame.time.get_ticks()
    tiempo_transcurrido = (tiempo_actual - tiempo_inicio) // 1000
    tiempo_restante = max(0, (tiempo_limite // 1000) - tiempo_transcurrido)

    if tiempo_restante == 0:
        tiempo_inicio = pygame.time.get_ticks()

    teclas = pygame.key.get_pressed()

    # Movimiento
    if teclas[pygame.K_UP]:
        velocidad += 0.2
        if velocidad > velocidad_max:
            velocidad = velocidad_max
    elif teclas[pygame.K_DOWN]:
        velocidad -= 0.2
        if velocidad < -velocidad_max / 2:
            velocidad = -velocidad_max / 2
    else:
        if velocidad > 0:
            velocidad -= 0.05
        if velocidad < 0:
            velocidad += 0.05

    if teclas[pygame.K_LEFT] and velocidad != 0:
        angulo += 3
    if teclas[pygame.K_RIGHT] and velocidad != 0:
        angulo -= 3

    rad = math.radians(angulo)
    coche_x += math.sin(rad) * velocidad
    coche_y -= math.cos(rad) * velocidad

    # Límites de la pista
    if coche_x < pista_rect.left + 15:
        coche_x = pista_rect.left + 15
    if coche_x > pista_rect.right - 15:
        coche_x = pista_rect.right - 15
    if coche_y < pista_rect.top + 25:
        coche_y = pista_rect.top + 25
    if coche_y > pista_rect.bottom - 25:
        coche_y = pista_rect.bottom - 25

    # --- DIBUJADO ---
    pantalla.blit(fondo, (0, 0))
    dibujar_coche(int(coche_x), int(coche_y), angulo)

    # HUD: solo se vuelve a renderizar el texto si cambia el valor
    vel_valor = int(abs(velocidad) * 20)
    if cache_vel[0] != vel_valor:
        cache_vel = (vel_valor, fuente.render(f"VEL: {vel_valor}", True, BLANCO))
    pantalla.blit(cache_vel[1], (20, 20))

    if cache_tiempo[0] != tiempo_restante:
        cache_tiempo = (
            tiempo_restante,
            fuente.render(f"TIEMPO: 00:{tiempo_restante:02d}", True, BLANCO),
        )
    pantalla.blit(cache_tiempo[1], (ANCHO // 2 - 100, 20))

    pantalla.blit(texto_record, (ANCHO - 250, 20))

    pygame.display.flip()
    reloj.tick(60)
