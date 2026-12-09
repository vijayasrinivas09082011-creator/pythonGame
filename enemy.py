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
    def draw(self, win):  # Don't draw the enemy if it's dead
        if self.isAttacking:
            image = pygame.image.load(r"sprites\enemySprites\attack.png")
            image = pygame.transform.scale(image, (self.width * 1.2, self.height * 1.2))
        else:
            image = pygame.image.load(r"sprites\enemySprites\idle.png")
            image = pygame.transform.scale(image, (self.width, self.height))  # Scale the image to the enemy's size
        if not self.isFacingRight:
            image = pygame.transform.flip(image, True, False)  # Flip the image horizontally if facing left
        win.blit(image, (self.rect.x, self.rect.y))
        self.draw_health_bar(win)
        self.draw_cooldown_bar(win)

    def move(self, player):
        in_attack_range = self.rect.inflate(self.width, self.height).colliderect(player.rect)

        if player.isAttacking and self.rect.colliderect(player.attack_rect):
            self.take_damage(player.attack_damage)
            player.isAttacking = False

        self.isFacingRight = player.rect.x >= self.rect.x

        if self.attack_animation_timer:
            self.attack_animation_timer -= 1
            self.isAttacking = in_attack_range and self.attack_animation_timer > 0
        elif self.attack_timer == self.ATTACK_COOLDOWN:
            self.isAttacking = in_attack_range
            if self.isAttacking:
                self.attack_animation_timer = self.ATTACK_DURATION
                self.attack_timer = 0
        else:
            self.isAttacking = False
            self.attack_timer += 1

        hitPlayer = self.isAttacking and self.rect.colliderect(player.rect) and not player.invulnerable
        if (hitPlayer):
            player.currHp -= 15
            player.is_hurt = 1 if player.is_hurt == 0 else 0
            player.invulnerable = True
            player.invulnerability_timer = 60
            self.isAttacking = False

        if not self.rect.colliderect(player.rect):
            self.rect.x += self.vel if player.rect.x > self.rect.x else -self.vel
            self.rect.y += self.vel if player.rect.y > self.rect.y else -self.vel
        if player.invulnerability_timer > 0:
            player.invulnerability_timer -= 1
            player.invulnerable = player.invulnerability_timer > 0
    def take_damage(self, amount):
        self.currHp -= amount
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
