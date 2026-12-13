import pygame
from math import sin, cos, pi

pygame.init()

WIDTH = 800
HEIGHT = 600

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Pytri")
clock = pygame.time.Clock()
running = True

dt = 0
angle = 0
radius = 5
orbit_r = 100
v1c = (255, 0, 0)
v2c = (0, 255, 0)
v3c = (0, 0, 255)

def barycentric_coordinates(x, y, a, b, c, detA):

    u1 = ((b.y - c.y) * (x - c.x) -
          (b.x - c.x) * (y - c.y)) / detA

    u2 = ((a.x - c.x) * (y - c.y) -
          (a.y - c.y) * (x - c.x)) / detA

    u3 = 1 - u1 - u2

    return u1, u2, u3

def calculate_detA(a, b, c):
    return (a.x - c.x) * (b.y - c.y) - \
           (b.x - c.x) * (a.y - c.y)

while running:
    # poll for events
    # pygame.QUIT event means the user clicked X to close your window
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                running = False

    # fill the screen with a color to wipe away anything from last frame
    screen.fill('black')

    x1 = WIDTH // 2 + (orbit_r * cos(angle))
    y1 = HEIGHT // 2 + (orbit_r * sin(angle))

    x2 = WIDTH // 2 + (orbit_r * cos(angle + (2 * pi / 3)))
    y2 = HEIGHT // 2 + (orbit_r * sin(angle + (2 * pi / 3)))

    x3 = WIDTH // 2 + (orbit_r * cos(angle+ (4 * pi / 3)))
    y3 = HEIGHT // 2 + (orbit_r * sin(angle+ (4 * pi / 3)))

    v1 = pygame.Vector2(x1, y1)
    v2 = pygame.Vector2(x2, y2)
    v3 = pygame.Vector2(x3, y3)

    
    xmin = min(x1, x2, x3)
    ymin = min(y1, y2, y3)
    xmax = max(x1, x2, x3)
    ymax = max(y1, y2, y3)

    # to have a bigger triangle (e.g. making orbit_r bigger) you will need numpy here
    detA = calculate_detA(v1, v2, v3)
    for x in range(int(xmin), int(xmax)):
        for y in range(int(ymin), int(ymax)):
            u1, u2, u3 = barycentric_coordinates(x + 0.5, y + 0.5, v1, v2, v3, detA)
            if u1 >= 0 and u2 >= 0 and u3 >= 0:
                r = u1 * v1c[0] + u2 * v2c[0] + u3 * v3c[0]
                g = u1 * v1c[1] + u2 * v2c[1] + u3 * v3c[1]
                b = u1 * v1c[2] + u2 * v2c[2] + u3 * v3c[2]
                screen.set_at((x, y), (int(r), int(g), int(b)))

    # pygame.draw.line(screen, '#a98bcb', v1, v2, 3)
    # pygame.draw.line(screen, '#a98bcb', v2, v3, 3)
    # pygame.draw.line(screen, '#a98bcb', v3, v1, 3)
    #
    # pygame.draw.circle(screen, '#d3b48c', v1, radius)
    # pygame.draw.circle(screen, '#829DB8', v2, radius)
    # pygame.draw.circle(screen, '#A65F83', v3, radius)

    # flip() the display to put your work on screen
    pygame.display.flip()

    dt = clock.tick(60) / 1000
    angle += dt
    pygame.display.set_caption(f"Pytri | {clock.get_fps():.1f} FPS")


pygame.quit()
