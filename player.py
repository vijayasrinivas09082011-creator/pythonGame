import pygame
from game_utils import Sprite

class Player(Sprite):
    def __init__(self, ScreenWidth, ScreenHeight, x, y):
        super().__init__(ScreenWidth = ScreenWidth, ScreenHeight = ScreenHeight, x=x, y=y,dmg=20, filepath="playerSprites", hp=75, vel=5)
        self.dash_cooldown = 15
        self.dash_timer = self.dash_cooldown

    @property
    def attack_rect(self):
        if self.isAttacking:
            return self.rect.inflate(super().WIDTH * 1.3, super().HEIGHT * 1.3)
        return self.rect.copy() 
    
    def move(self, keys):
        self.attack()
        if (keys[pygame.K_a] or keys[pygame.K_LEFT]):  # Move left
            self.x -= self.vel
            self.isFacingRight = False
        if (keys[pygame.K_d] or keys[pygame.K_RIGHT]):  # Move right
            self.x += self.vel
            self.isFacingRight = True
        if (keys[pygame.K_w] or keys[pygame.K_UP]):  # Move up
            self.y -= self.vel
        if (keys[pygame.K_s] or keys[pygame.K_DOWN]):  # Move down
            self.y += self.vel

        self.dash_timer -= 1 if self.dash_timer == 1 else 0
  
    def attack(self):
        if self.attack_cooldown_timer > 0:
            self.attack_cooldown_timer -= 1 # decrements timer so player can eventually attack
        self.isAttacking = (
            pygame.mouse.get_just_pressed()[0] and self.attack_cooldown_timer == 0 # checks if left click is pressed down
        )
        if self.isAttacking:
            print("attack")
            self.attack_cooldown_timer = self.ATTACK_COOLDOWN # resets cooldown so player can not spam attack

    def dash(self, keys):
        if self.dash_timer == 0:
            #write dash logic
            pass
        #decrement dash counter
        if self.dash_timer >= 1:
            self.dash_timer -= 1