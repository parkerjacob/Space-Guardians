import pygame
from pygame.sprite import Sprite

class Map(Sprite):
    def __init__(self, *args):
        super().__init__(*args)
        self.image = pygame.image.load("images/background.png")
        self.world_rect = self.image.get_rect().copy()
        self.world_rect.left = -1080
