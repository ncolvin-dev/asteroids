import pygame
from constants import *
import player

def main():
    print("Starting Asteroids!")
    print("Screen width: 1280")
    print("Screen height: 720")
    clock = pygame.time.Clock()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    dt = 0
    player1 = player.Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    while True:
        pygame.Surface.fill(screen, "black")
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        dt = clock.tick(FPS) / 1000
        # print(dt)
        player1.draw(screen)
        player1.update(dt)
        pygame.display.flip()


if __name__ == "__main__":
    main()
