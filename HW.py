import pygame

pygame.init()

screen_width = 640
screen_height = 480
screen = pygame.display.set_mode((640, 480))

pygame.display.set_caption("My first game screen")

WHITE = (255, 255, 255)
RED = (255, 0, 0)
BLACK = (0, 0, 0)

font = pygame.font.SysFont("Arial", 32)
text_surface = font.render("Pygame Elements", True, BLACK)
text_rect = text_surface.get_rect(center=(320, 100))

rect_width, rect_height = 150, 80
centered_rect = pygame.Rect((320 - rect_width // 2), 
                            (240 - rect_height // 2), 
                            rect_width, rect_height)

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill(WHITE)

    pygame.draw.rect(screen, RED, centered_rect)

    screen.blit(text_surface, text_rect)

    pygame.display.flip()

pygame.quit()