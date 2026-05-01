import random
import pygame
import math
from pygame.sprite import Sprite

class Enemy(Sprite):
    def __init__(self, type, x, y, *groups):
        super().__init__(*groups)
        self.type = type
        self.angle = 0
        if type == 1:
            self.image = pygame.image.load("images/meteorLarge.png").convert_alpha()
            self.vx = random.randint(-10, 10)
            self.vy = random.randint(-10, 10)
        elif type == 2:
            self.image = pygame.image.load("images/ufo.png").convert_alpha()
        elif type == 3:
            self.image = pygame.image.load("images/rotator.png").convert_alpha()
            self.x = x
            self.y = y
            self.radius = random.randint(100,500)
            self.angle = 360
            self.speed = .3
        self.world_rect = self.image.get_rect(topleft=(x, y))


    def update(self, player, level):
        if self.type == 1:
            self.world_rect.x += self.vx
            self.world_rect.y += self.vy
        if self.type == 2:
            x = player.world_rect.x - self.world_rect.centerx
            y = player.world_rect.y - self.world_rect.centery

            if x > 0:
                self.world_rect.x += (2 + level)
            else: self.world_rect.x -= (2 + level)

            if y > 0:
                self.world_rect.y += (2 + level)
            else: self.world_rect.y -= (2 + level)

        if self.type == 3:
            self.angle += (self.speed * level)
            self.world_rect.centerx = self.x + math.cos(math.radians(self.angle)) * self.radius
            self.world_rect.centery = self.y + math.sin(math.radians(self.angle)) * self.radius

    def draw(self, screen):
        screen.blit(self.image, self.world_rect)