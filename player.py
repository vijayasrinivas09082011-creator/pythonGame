import pygame
from game_utils import Sprite

class Player(Sprite):
    def __init__(self, x, y):
        super().__init__(x=x, y=y,dmg=20, filepath="playerSprites", hp=75, vel=5)
    @property
    def attack_rect(self):
        if self.isAttacking:
            return self.rect.inflate(super().WIDTH * 1.3, super().HEIGHT * 1.3)
        return self.rect.copy() 
    
    def move(self, keys):
        if self.attack_cooldown_timer > 0:
            self.attack_cooldown_timer -= 1 # decrements timer so player can eventually attack
        self.isAttacking = (
            keys[pygame.K_SPACE] and self.attack_cooldown_timer == 0
        )
        if self.isAttacking:
            self.attack_cooldown_timer = self.ATTACK_COOLDOWN # resets cooldown so player can not spam attack
        if (keys[pygame.K_a] or keys[pygame.K_LEFT]) and self.x - self.vel > 0:  # Move left
            self.x -= self.vel
            self.isFacingRight = False
        if (keys[pygame.K_d] or keys[pygame.K_RIGHT]) and self.x + self.vel + super().WIDTH < 800:  # Move right
            self.x += self.vel
            self.isFacingRight = True
        if (keys[pygame.K_w] or keys[pygame.K_UP]) and self.y - self.vel > 0:  # Move up
            self.y -= self.vel
        if (keys[pygame.K_s] or keys[pygame.K_DOWN]) and self.y + self.vel + super().HEIGHT < 500:  # Move down
            self.y += self.vel
    
    @property
    def x(self):
        return self.rect.x
    @property
    def y(self):
        return self.rect.y
    @x.setter
    def x(self, value):
        self.rect.x = value
    @y.setter
    def y(self, value):
        self.rect.y = value

