import random
import sys
import pygame
from pygame.sprite import Group
from viewport import Viewport
from map import Map
from laser import Laser
from player import Player
from enemy import Enemy

class Game:
    def __init__(self):
        pygame.display.init()
        pygame.font.init()
        self.font = pygame.font.SysFont("Arial", 30)
        self.message = ""

        self.width = 1600
        self.height = 1080
        self.world_width = 3000
        self.world_height = 1080
        self.screen = pygame.display.set_mode((self.width, self.height))
        pygame.display.set_caption("Space Defenders")

        self.clock = pygame.time.Clock()
        self.fps = 60

        self.map_group = Group()
        self.map_group.add(Map())

        self.player = Player()
        self.player_group = Group()
        self.player_group.add(self.player)

        self.level = 1
        self.enemy_group = Group()
        self.create_level(1)
        self.laser_group = Group()
        self.viewport = Viewport()
        self.viewport.update(self.player)

        self.waiting = False
        self.game_over = False

    def create_level(self, level):
        self.enemy_group.empty()
        if level >= 1:
            for i in range(1 * level):
                x = random.randint(0, self.world_width)
                y = random.randint(0, self.world_height)
                self.enemy_group.add(Enemy(1, x, y))

            for i in range(1 * level):
                x = random.randint(0, self.world_width)
                y = random.randint(0, self.world_height)
                self.enemy_group.add(Enemy(2, x, y))

            for i in range(1 * level):
                x = random.randint(0, self.world_width)
                y = random.randint(0, self.world_height)
                self.enemy_group.add(Enemy(3, x, y))

    def game_loop(self):
        while True:
            keys = pygame.key.get_pressed()
            self.player.handle_movement(keys)
            self.handle_events()
            self.draw()
            self.update()
            pygame.display.flip()
            self.clock.tick(self.fps)

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    self.shoot()

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN and self.waiting:
                    self.waiting = False
                    self.laser_group.empty()
                    if self.game_over:
                        self.level = 1
                        self.game_over = False
                    else:
                        self.level += 1
                    self.player = Player()
                    self.player_group.empty()
                    self.player_group.add(self.player)
                    self.create_level(self.level)

    def shoot(self):
        x = self.player.world_rect.centerx
        y = self.player.world_rect.centery
        if self.player.direction == "up":
            y -= 60
        elif self.player.direction == "down":
            y += 60
        elif self.player.direction == "left":
            y += 34
            x -= 80
        else:
            y += 34
            x += 30
        laser = Laser(x, y, self.player.direction)
        self.laser_group.add(laser)


    def update(self):
        if not self.waiting:
            self.player_group.update()
            self.enemy_group.update(self.player, self.level)
            self.laser_group.update()
            self.viewport.update(self.player)
            self.check_collisions()
            self.check_state()

    def check_collisions(self):
        for laser in self.laser_group:
            for enemy in self.enemy_group:
                if enemy.type == 1 or enemy.type == 2:
                    if laser.world_rect.colliderect(enemy.world_rect):
                        laser.kill()
                        enemy.kill()

        for player in self.player_group:
            for enemy in self.enemy_group:
                if enemy.type == 2:
                    if player.world_rect.colliderect(enemy.world_rect):
                        enemy.kill()
                        self.message = "Player died! Press ENTER to restart"
                        self.waiting = True
                        self.game_over = True
                else:
                    if player.world_rect.colliderect(enemy.world_rect):
                        self.message = "Player died! Press ENTER to restart"
                        self.waiting = True
                        self.game_over = True

    def draw(self):
        self.screen.fill((0, 0, 0))
        self.viewport.draw_group(self.map_group, self.screen)
        self.viewport.draw_group(self.player_group, self.screen)
        self.viewport.draw_group(self.enemy_group, self.screen)
        self.viewport.draw_group(self.laser_group, self.screen)

        if self.waiting:
            text_surface = self.font.render(self.message, True, (255, 255, 255))
            text_rect = text_surface.get_rect(center=(self.width // 2, self.height // 2))
            self.screen.blit(text_surface, text_rect)


    def check_state(self):
        if self.waiting:
            return
        has_ufo = any(e.type == 2 for e in self.enemy_group)
        if not has_ufo:
            self.message = f"Level {self.level} complete! Press ENTER to continue."
            self.printed = True
            self.waiting = True

if __name__ == '__main__':
    Game().game_loop()