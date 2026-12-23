import pygame
from game_utils import Sprite

class Player(Sprite):
    def __init__(self, ScreenWidth, ScreenHeight, x, y):
        super().__init__(ScreenWidth = ScreenWidth, ScreenHeight = ScreenHeight, x=x, y=y,dmg=20, filepath="playerSprites", hp=75, vel=5)
        self.dash_cooldown = 15
        self.dash_timer = self.dash_cooldown
        self.dash_distance = 25

    @property
    def attack_rect(self):
        if self.isAttacking:
            return self.rect.inflate(super().WIDTH * 1.3, super().HEIGHT * 1.3)
        return self.rect.copy() 
    
    def move(self, keys):
        self.attack()
        if (keys[pygame.K_a] or keys[pygame.K_LEFT]):  # Move left
            self.x -= self.vel
            self.isFacing = "left"
        if (keys[pygame.K_d] or keys[pygame.K_RIGHT]):  # Move right
            self.x += self.vel
            self.isFacing = "right"
        if (keys[pygame.K_w] or keys[pygame.K_UP]):  # Move up
            self.y -= self.vel
            self.isFacing = "up"
        if (keys[pygame.K_s] or keys[pygame.K_DOWN]):  # Move down
            self.y += self.vel
            self.isFacing = "down"
        self.dash(keys)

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
        if self.dash_timer == 0 and keys[pygame.K_SPACE]:
            #write dash logic
            x_movement = 0
            y_movement = 0
            if self.isFacing == "right":
                x_movement += self.dash_distance
            else:
                x_movement -= self.dash_distance
            if self.isFacing == "up":
                y_movement += self.dash_distance
            else:
                y_movement -= self.dash_distance
            self.x += x_movement
            self.y += y_movement
            self.dash_timer = self.dash_cooldown
            pass
        #decrement dash counter
        if self.dash_timer >= 1:
            self.dash_timer -= 1