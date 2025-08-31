# this allows us to use code from
# the open-source pygame library
# throughout this file
import pygame
import sys

from constants import *
from circleshape import *
from player import *
from asteroid import *
from asteroidfield import *

    
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

def main():
    print("Starting Asteroids!")
    print (f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    
    AsteroidField.containers = (updatable,)
    Asteroid.containers = (updatable, drawable, asteroids)
    Player.containers = (updatable, drawable)
    Shot.containers=(updatable,drawable,shots)
    
    clock = pygame.time.Clock()
    player = Player(SCREEN_WIDTH/2, SCREEN_HEIGHT/2)    
    asteroid_field = AsteroidField()
    dt =0
    
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        pygame.Surface.fill(screen, "black")
        updatable.update(dt)
        
        for asteroid in asteroids:
            if player.CheckCollisions(asteroid):
                print ("Gamer Over!")
                sys.exit()
        
        for asteroid in asteroids:
            for shot in shots:
                if asteroid.CheckCollisions(shot):
                    shot.kill()
                    asteroid.split()


        for drawables in drawable:
            drawables.draw(screen)
        pygame.display.flip()
        dt = clock.tick(60)/1000
        

if __name__ == "__main__":
    main()
