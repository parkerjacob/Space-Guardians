import pygame
from pygame.sprite import Sprite

class Player(Sprite):
    def __init__(self, *groups):
        super().__init__(*groups)
        self.image = pygame.image.load('images/playership.png').convert_alpha()
        self.facingup = self.image
        self.facingleft = pygame.transform.rotate(self.image, 90)
        self.facingright = pygame.transform.rotate(self.image, 270)
        self.facingdown = pygame.transform.rotate(self.image, 180)
        self.world_rect = self.image.get_rect().move(0, 300)

        self.vx = 0
        self.vy = 0
        self.speed = 10
        self.boosting = False
        self.direction = "up"

    def update(self):
        if self.boosting:
            self.speed = 15
        else:
            self.speed = 10

        self.world_rect.x += self.vx
        self.world_rect.y += self.vy

        if self.world_rect.x > 3000:
            self.world_rect.x = 0
        elif self.world_rect.x < 0:
            self.world_rect.x = 3000

    def handle_movement(self, keys):
        self.vx = 0
        self.vy = 0

        if keys[pygame.K_LEFT]:
            self.vx -= self.speed
            self.image = self.facingleft
            self.direction = "left"
        if keys[pygame.K_RIGHT]:
            self.vx += self.speed
            self.image = self.facingright
            self.direction = "right"
        if keys[pygame.K_UP]:
            self.vy -= self.speed
            self.image = self.facingup
            self.direction = "up"
        if keys[pygame.K_DOWN]:
            self.vy += self.speed
            self.image = self.facingdown
            self.direction = "down"
        self.boosting = keys[pygame.K_LSHIFT]

    def draw(self, screen):
        screen.blit(self.image, self.world_rect)