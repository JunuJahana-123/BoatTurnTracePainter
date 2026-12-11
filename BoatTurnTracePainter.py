import pygame
import sys

pygame.init()
WIDTH, HEIGHT = 600, 450
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Boat Turn Trace Painter [Pygame]")
clock = pygame.time.Clock()

bx, by = 100, 225
route_trace = []

font = pygame.font.SysFont("Segoe UI", 16)

running = True
while running:
    screen.fill((224, 242, 254))

    keys = pygame.key.get_pressed()
    if keys[pygame.K_RIGHT]:
        bx += 3
    if keys[pygame.K_LEFT]:
        bx -= 3
    if keys[pygame.K_UP]:
        by -= 3
    if keys[pygame.K_DOWN]:
        by += 3

    route_trace.append((bx, by))
    if len(route_trace) > 300:
        route_trace.pop(0)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    # Draw Route Trace
    for p in route_trace:
        pygame.draw.circle(screen, (59, 130, 246), p, 4)

    # Draw Buoy
    pygame.draw.circle(screen, (239, 68, 68), (450, 225), 16)

    # Draw Boat
    pygame.draw.circle(screen, (16, 185, 129), (bx, by), 12)

    txt = font.render("Steer boat around red buoy using Arrow Keys", True, (30, 41, 59))
    screen.blit(txt, (16, 16))

    pygame.display.flip()
    clock.tick(60)
