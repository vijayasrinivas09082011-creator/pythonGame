import pygame
pygame.font.init()
d = 50 
running = True


def draw_bar(win, x, y, width, height, value, max_value, background, foreground):
    ratio = max(0, min(value / max_value, 1))
    fill_width = int(width * ratio)
    pygame.draw.rect(win, background, (x, y, width, height))
    pygame.draw.rect(win, foreground, (x, y, fill_width, height))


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
        self.idleSprites = []
        for i in range(6):
            fp = f"sprites\playerSprites\idle\idle{i}.png"
            img = pygame.image.load(fp)
            img = pygame.transform.scale(img, (self.width, self.height))
            self.idleSprites.append(img)
        self.idle_counter = 0
        self.attacking_sprite = pygame.transform.scale(pygame.image.load(r"sprites\playerSprites\attack.png"),  (self.width * 1.2, self.height * 1.2))
        self.hurt_sprites = []
        for i in range(2):
            img = pygame.transform.scale(pygame.image.load(f"sprites\playerSprites\hrt\hrt{i}.png"), (self.width, self.height))
            self.hurt_sprites.append(img)
        self.is_hurt = 0 # 0 = not hurt, 1 = first sprite, 2 = second sprite
    def draw(self, win):
        if self.currHp <= 0:
            global running
            running = False  # Stop the game if the enemy is dead
            return
        if self.isAttacking or self.attack_cooldown_timer == self.ATTACK_COOLDOWN:
            image = self.attacking_sprite  # Scale the image to the player's size
        elif self.is_hurt > 0:
            image = self.hurt_sprites[int(self.is_hurt) - 1]
            self.is_hurt += 0.25
            self.is_hurt %= 2
        else:
            image = self.idleSprites[int(self.idle_counter)]
            self.idle_counter += 0.1
            self.idle_counter %= len(self.idleSprites)  # Scale the image to the player's size
        if not self.isFacingRight:
            image = pygame.transform.flip(image, True, False)  # Flip the image horizontally if facing left
        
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
        return self.rect.copy()
    
    def move(self, keys):
        if self.attack_cooldown_timer > 0:
            self.attack_cooldown_timer -= 1
        self.isAttacking = (
            keys[pygame.K_SPACE] and self.attack_cooldown_timer == 0
        )
        if self.isAttacking:
            self.attack_cooldown_timer = self.ATTACK_COOLDOWN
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


class RpgGame:
    def __init__(self):
        self.WIDTH = 800
        self.HEIGHT = 500
        self.WIN = pygame.display.set_mode((self.WIDTH, self.HEIGHT))
        self.CLOCK = pygame.time.Clock()
        self.bg_image = pygame.image.load(r"sprites\bg.jpg")
        self.bg_image = pygame.transform.scale(self.bg_image, (self.WIDTH, self.HEIGHT))

        self.player = Player(self.WIDTH // 2 - Player.width // 2, self.HEIGHT // 2 - Player.height // 2)
        self.enemies = [ Enemy(100, 100), Enemy(700, 400) ]

    def run_game(self):
        global running
        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
            self.check_movement()
            self.draw_window()
            self.CLOCK.tick(60)# Limit the frame rate to 60 FPS
        if not running:
            self.lose_screen()  # Check if the player has lost the game
        pygame.quit()

    def draw_window(self):
        self.WIN.blit(self.bg_image, (0, 0))  # Draw the background image
        self.player.draw(self.WIN)
        self.player.draw_health_bar(self.WIN)
        self.player.draw_cooldown_bar(self.WIN)
        for enemy in self.enemies:
            if enemy.currHp <= 0:  # Only draw the enemy if it's alive
                self.enemies.remove(enemy)
            else:
                enemy.draw(self.WIN)
        pygame.display.update()  # Update the display

    def check_movement(self):
        keys = pygame.key.get_pressed()
        self.player.move(keys)
        self.move_enemies()

    def move_enemies(self):
        for enemy in self.enemies:
            enemy.move(self.player)

    def lose_screen(self):
        font = pygame.font.SysFont("comicsans", 50)
        text = font.render("You Lost!", True, (255, 0, 0))
        self.WIN.blit(text, (self.WIDTH // 2 - text.get_width() // 2, self.HEIGHT // 2 - text.get_height() // 2))
        pygame.display.update()
        pygame.time.delay(3000)  # Display the lose screen for 3 seconds

if __name__ == "__main__":
    game = RpgGame()
    game.run_game()