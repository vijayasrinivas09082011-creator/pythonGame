import pygame
from game_utils import d, draw_bar


class Enemy:
    width = height = d
    ATTACK_DURATION = 30
    ATTACK_COOLDOWN = 70
    def __init__(self, x, y):
        self.rect = pygame.Rect(x, y, self.width, self.height)
        self.vel = 2  # Enemy speed
        self.isFacingRight = True  # Track the direction the enemy is facing
        self.isAttacking = False  # Track if the enemy is attacking
        self.attack_timer = self.ATTACK_COOLDOWN
        self.attack_animation_timer = 0
        self.maxHp = 40
        self.currHp = self.maxHp  # Track the enemy's current health
        self.attack_sprite = pygame.transform.scale(pygame.image.load("sprites/enemySprites/attack.png"), (self.width * 1.2, self.height * 1.2))
        self.idle_sprites = []
        self.idle_counter = 0
        for i in range(6):
            img = pygame.transform.scale(pygame.image.load(f"sprites/enemySprites/idle/idle{i}.png"), (self.width, self.height))
            self.idle_sprites.append(img)
        self.hurt_sprites = []
        self.is_hurt = -1 # 0 = not hurt, 1 = first sprite, 2 = second sprite
        for i in range(2):
            img = pygame.transform.scale(pygame.image.load(f"sprites/enemySprites/hrt/hrt{i}.png"), (self.width, self.height))
            self.hurt_sprites.append(img)
    def draw(self, win):  # Don't draw the enemy if it's dead
        if self.isAttacking:
            image = self.attack_sprite
        elif self.is_hurt > -1:
            self.is_hurt += 0.1
            if int(self.is_hurt) >= 2:
                self.is_hurt = -1
            image = self.hurt_sprites[int(self.is_hurt)]
        else:
            image = self.idle_sprites[int(self.idle_counter)]
            self.idle_counter += 0.1  
            self.idle_counter %= len(self.idle_sprites)
        if not self.isFacingRight:
            image = pygame.transform.flip(image, True, False)  # Flip the image horizontally if facing left
        win.blit(image, (self.rect.x, self.rect.y))
        self.draw_health_bar(win)
        self.draw_cooldown_bar(win)

    def move(self, player):
        in_attack_range = self.rect.inflate(self.width, self.height).colliderect(player.rect) #checks if player is in enemy attacking range
        if player.isAttacking and self.rect.colliderect(player.attack_rect): # checks if the enemy was hit by the player
            self.take_damage(player.attack_damage)
            player.isAttacking = False

        self.isFacingRight = player.rect.x >= self.rect.x

        if self.attack_animation_timer: 
            # this lets the program know how long the enemy is attacking and how long it needs to use attack sprite over an idle sprite
            self.attack_animation_timer -= 1
            self.isAttacking = in_attack_range and self.attack_animation_timer > 0
        elif self.attack_timer == self.ATTACK_COOLDOWN: # this checks if the enemy can attack again
            self.isAttacking = in_attack_range 
            if self.isAttacking: # if the enemy can attack and is in range of the player, it will attack and reset its cooldown
                self.attack_animation_timer = self.ATTACK_DURATION
                self.attack_timer = 0
        else:
            self.isAttacking = False
            self.attack_timer += 1 # this ensures the enemy can eventually attack again

        hitPlayer = self.isAttacking and self.rect.colliderect(player.rect) and not player.invulnerable 
        # checks if player was hit while they were not invulnerable
        if (hitPlayer):
            player.currHp -= 15
            player.is_hurt = 0
            player.invulnerable = True
            player.invulnerability_timer = 60
            self.isAttacking = False

        if not self.rect.colliderect(player.rect): # if the enemy can still move to get to the player, this makes sure it moves toward the player
            self.rect.x += self.vel if player.rect.x > self.rect.x else -self.vel
            self.rect.y += self.vel if player.rect.y > self.rect.y else -self.vel
        if player.invulnerability_timer > 0: #this makes sure enemies can not spam attack the player all at once
            player.invulnerability_timer -= 1
            player.invulnerable = player.invulnerability_timer > 0
    
    def take_damage(self, amount):
        self.currHp -= amount
        self.is_hurt = 0
        if self.currHp <= 0:
            self.currHp = 0  # Ensure health doesn't go below 0 
            return True  # Enemy is dead
            # Handle enemy death here (e.g., remove from game, play animation, etc.)
        return False  # Enemy is still alive

    def draw_health_bar(self, win):
        bar_width = 75
        bar_height = 10
        x = self.rect.x + self.width // 2 - bar_width // 2
        draw_bar(win, x, self.rect.y - 15, bar_width, bar_height, self.currHp, self.maxHp, (255, 0, 0), (0, 255, 0))

    def draw_cooldown_bar(self, win):
        bar_width = 75
        bar_height = 5
        x = self.rect.x + self.width // 2 - bar_width // 2
        draw_bar(win, x, self.rect.y - 25, bar_width, bar_height, self.attack_timer, self.ATTACK_COOLDOWN, (128, 128, 128), (255, 255, 0))
