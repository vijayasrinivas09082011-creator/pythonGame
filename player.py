import pygame
from game_utils import d, draw_bar

class Player:
    width = height = d
    ATTACK_COOLDOWN = 30

    def __init__(self, x, y):
        self.rect = pygame.Rect(x, y, self.width, self. height)
        self.vel = 5  # Player speed
        self.attack_damage = 10  # Track the player's attack damage
        self.attack_cooldown_timer = 0
        self.x = x
        self.y = y
        self.isFacingRight = True  # Track the direction the player is facing
        self.isAttacking = False
        self.maxHp = 100  # Track the player's maximum health
        self.currHp = self.maxHp  # Track the player's current health
        self.invulnerable = False
        self.invulnerability_timer = 0 # Track the invulnerability timer
        self.idle_sprites = []
        for i in range(6):
            img = pygame.transform.scale(pygame.image.load(f"sprites/playerSprites/idle/idle{i}.png"), (self.width, self.height))
            self.idle_sprites.append(img)
        self.idle_counter = 0
        self.attacking_sprite = pygame.transform.scale(pygame.image.load("sprites/playerSprites/attack.png"),  (self.width * 1.2, self.height * 1.2))
        self.hurt_sprites = []
        for i in range(2):
            img = pygame.transform.scale(pygame.image.load(f"sprites/playerSprites/hrt/hrt{i}.png"), (self.width, self.height))
            self.hurt_sprites.append(img)
        self.is_hurt = -1 # -1 = not hurt, 0 = first sprite, 1 = second sprite
    
    def draw(self, win):
        if self.currHp <= 0:
            return # if player has no hp, they will not be drawn
        #if/else chain chooses what sprite of the player to draw based on what is happening
        if self.isAttacking or self.attack_cooldown_timer == self.ATTACK_COOLDOWN:
            image = self.attacking_sprite 
        elif self.is_hurt > -1:
                self.is_hurt += 0.1
                if int(self.is_hurt) >= 2:
                    self.is_hurt = -1
                image = self.hurt_sprites[int(self.is_hurt)]
        else:
            image = self.idle_sprites[int(self.idle_counter)]
            self.idle_counter += 0.1
            self.idle_counter %= len(self.idle_sprites)  #resets counter to a low integer to not waste storage(i think thats how it works)
        if not self.isFacingRight:
            image = pygame.transform.flip(image, True, False)  #makes sure player is facing right direction
        
        win.blit(image, (self.x, self.y))
    
    def draw_health_bar(self, win):
        bar_width = 200
        bar_height = 20
        draw_bar(win, 10, 10, bar_width, bar_height, self.currHp, self.maxHp, (255, 0, 0), (0, 255, 0))

    def draw_cooldown_bar(self, win):
        bar_width = 200
        bar_height = 8
        cooldown_progress = self.ATTACK_COOLDOWN - self.attack_cooldown_timer
        draw_bar(win, 10, 35, bar_width, bar_height, cooldown_progress, self.ATTACK_COOLDOWN, (128, 128, 128), (255, 255, 0))
    
    @property
    def attack_rect(self):
        if self.isAttacking:
            return self.rect.inflate(self.width // 2, self.height // 2)
        return self.rect.copy() #inflates the users hitbox to match the attacking sprite
    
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
        if (keys[pygame.K_d] or keys[pygame.K_RIGHT]) and self.x + self.vel + self.width < 800:  # Move right
            self.x += self.vel
            self.isFacingRight = True
        if (keys[pygame.K_w] or keys[pygame.K_UP]) and self.y - self.vel > 0:  # Move up
            self.y -= self.vel
        if (keys[pygame.K_s] or keys[pygame.K_DOWN]) and self.y + self.vel + self.height < 500:  # Move down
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

