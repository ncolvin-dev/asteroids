import pygame
import sys
from constants import *
import player              
import asteroid
import asteroidfield
import shot

def main():
    updatable = pygame.sprite.Group()
    drawable  = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots     = pygame.sprite.Group()
    player.Player.containers = (updatable, drawable)
    player1 = player.Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    asteroid.Asteroid.containers = (asteroids, updatable, drawable)
    asteroidfield.AsteroidField.containers = ((updatable))
    asteroidfield1 = asteroidfield.AsteroidField()
    shot.Shot.containers = (shots, updatable, drawable)
    clock = pygame.time.Clock()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    dt = 0
    print("Starting Asteroids!")
    print("Screen width: 1280")
    print("Screen height: 720")
    while True:
        # Clear screen
        pygame.Surface.fill(screen, "black")
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        dt = clock.tick(FPS) / 1000

        # Get new player position
        updatable.update(dt)

        # Draw new player position
        for s in drawable:
            s.draw(screen)

        # Create asteroids
        for a in asteroids:
            for s in shots:
                if s.check_col(a):
                    a.split()
            if a.check_col(player1):
                print("Game Over!")
                sys.exit(1)

        # Draw new frame onto the screen
        pygame.display.flip()


if __name__ == "__main__":
    main()
