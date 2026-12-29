import circleshape
import constants
import pygame


class Shot(circleshape.CircleShape):
    def __init__(self, x, y):
        super().__init__(x, y, constants.SHOT_RADUIS)

    # to be overriden with shot specific logic
    def draw(self, screen: pygame.Surface) -> None:
        pygame.draw.circle(screen,"white",self.position,self.radius,constants.LINE_WIDTH)
    
    def update(self, dt: float) -> None:
        self.position += self.velocity * dt