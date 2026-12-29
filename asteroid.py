import circleshape
import constants
import pygame
import random
from logger import log_event

class Asteroid(circleshape.CircleShape):

    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)

    def draw(self, screen: pygame.Surface) -> None:
        pygame.draw.circle(screen,"white",self.position,self.radius,constants.LINE_WIDTH)

    def update(self, dt: float) -> None:
        self.position += self.velocity * dt

    def split(self) -> None:
        pygame.sprite.Sprite.kill(self)
        if(self.radius < constants.ASTEROID_MIN_RADIUS):
            return

        log_event("asteroid_split")
        new_rotation = random.uniform(20, 50)
        new_radius = self.radius - constants.ASTEROID_MIN_RADIUS
        new_astroid_A = Asteroid(self.position.x,self.position.y,new_radius)
        new_astroid_A.velocity = self.velocity.rotate(new_rotation) * 1.2
        new_astroid_B = Asteroid(self.position.x,self.position.y,new_radius)
        new_astroid_B.velocity = self.velocity.rotate(-new_rotation) * 1.2
