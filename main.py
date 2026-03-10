import pygame
import sys
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state, log_event

def main():

    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    
    pygame.init()

    ## tamaño pantalla
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    ## reloj para fijar FPS
    clock = pygame.time.Clock()
    ## delta time (tiempo de espera)
    dt = 0

    ## se definen grupos para iterar sobre todos en vez de uno por uno
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable) ## no es un asteroide en si, pero si se actualiza
    Shot.containers = (shots, drawable, updatable)

    asteroid_field = AsteroidField()

     ## jugador (ubicacion)
    player = Player( SCREEN_WIDTH / 2 , SCREEN_HEIGHT / 2)
    

    ## loop infinito del juego
    while True:

        ## funcion de logger
        log_state()

        ## leer inputs de usuario
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        ## base pantalla negra
        screen.fill("black")

        ## llenar pantalla con cosas

        updatable.update(dt)

        for asteroid in asteroids:
            if player.collides_with(asteroid):
                log_event("player_hit")
                print ("Game over!")
                sys.exit()
            for shot in shots:
                for asteroid in asteroids:
                    if shot.collides_with(asteroid):
                        log_event("asteroid_shot")
                        shot.kill()
                        asteroid.split()

        for item in drawable:
            item.draw(screen)

        ## refresca pantalla --- render
        pygame.display.flip()


        ## tick espera el tiempo requerido, y retorna el tiempo que pasó, divide en 1000 para convertir de milisec a sec
        dt = clock.tick(60) / 1000






if __name__ == "__main__":
    main()
