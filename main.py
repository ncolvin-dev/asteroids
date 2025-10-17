import pygame
from constants import *
import player                           
import asteroid
import asteroidfield

def main():
    updatable = pygame.sprite.Group()
    drawable  = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()

    player.Player.containers = (updatable, drawable)
    player1 = player.Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)

    asteroid.Asteroid.containers = (asteroids, updatable, drawable)
    asteroidfield.AsteroidField.containers = ((updatable))
    asteroidfield1 = asteroidfield.AsteroidField()

    print("Starting Asteroids!")
    print("Screen width: 1280")
    print("Screen height: 720")

    clock = pygame.time.Clock()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    dt = 0
    while True:
        pygame.Surface.fill(screen, "black")
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        dt = clock.tick(FPS) / 1000
        # print(dt)
        for s in drawable:
            s.draw(screen)
        updatable.update(dt)

        pygame.display.flip()


if __name__ == "__main__":
    main()
