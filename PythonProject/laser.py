import pygame
from pygame.sprite import Sprite

class Laser(Sprite):
    def __init__(self, x, y, direction):
        super().__init__()
        self.vx = 0
        self.vy = 0
        self.image = pygame.image.load("images/laser.png").convert_alpha()
        self.facingup = self.image
        self.facingleft = pygame.transform.rotate(self.image, 90)
        self.facingright = pygame.transform.rotate(self.image, 270)
        self.facingdown = pygame.transform.rotate(self.image, 180)
        self.world_rect = self.image.get_rect(center=(x, y))
        self.speed = 20

        if direction == "up":
            self.vx = 0
            self.vy -= self.speed
            self.image = self.facingup
        elif direction == "down":
            self.vx = 0
            self.vy += self.speed
            self.image = self.facingdown
        elif direction == "left":
            self.vx -= self.speed
            self.vy = 0
            self.image = self.facingleft
        elif direction == "right":
            self.vx += self.speed
            self.vy = 0
            self.image = self.facingright

    def update(self):
        self.world_rect.x += self.vx
        self.world_rect.y += self.vy