import pygame

# ---------- Configuración ----------
ANCHO, ALTO = 1280, 720
INTERVALO_MS = 3000  # cambia de imagen cada 3 segundos

RUTA_MUSICA = "Media/musica.mp3"
RUTAS_IMAGENES = [
    "Media/imagen1.jpg",
    "Media/imagen2.jpg",
    "Media/imagen3.jpg",
]

# ---------- Inicialización ----------
pygame.init()
pygame.mixer.init()
screen = pygame.display.set_mode((ANCHO, ALTO))
pygame.display.set_caption("Mi secuencia de imágenes con música")
clock = pygame.time.Clock()

# ---------- Cargar imágenes y ajustarlas a la ventana ----------
imagenes = []
for ruta in RUTAS_IMAGENES:
    img = pygame.image.load(ruta).convert()
    img = pygame.transform.scale(img, (ANCHO, ALTO))
    imagenes.append(img)

# ---------- Música ----------
pygame.mixer.music.load(RUTA_MUSICA)
pygame.mixer.music.play(-1)  # -1 = en bucle

# ---------- Temporizador ----------
indice = 0
ultimo_cambio = pygame.time.get_ticks()

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    ahora = pygame.time.get_ticks()
    if ahora - ultimo_cambio >= INTERVALO_MS:
        indice = (indice + 1) % len(imagenes)
        ultimo_cambio = ahora

    screen.blit(imagenes[indice], (0, 0))
    pygame.display.flip()
    clock.tick(60)

pygame.quit()