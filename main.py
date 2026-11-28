import pygame
pygame.font.init()
d = 50 
running = True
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
        attack_range = self.rect.inflate(self.width, self.height)
        in_attack_range = attack_range.colliderect(player.rect)

        if (
            player.isAttacking
            and player.attack_cooldown_timer == 0
            and self.rect.colliderect(player.attack_rect)
        ):
            self.take_damage(player.attack_damage)
            player.attack_cooldown_timer = player.ATTACK_COOLDOWN

        if player.rect.x < self.rect.x:
            self.isFacingRight = False
        else:
            self.isFacingRight = True

        if self.attack_animation_timer > 0:
            self.attack_animation_timer -= 1
            self.isAttacking = in_attack_range and self.attack_animation_timer > 0
        else:
            self.isAttacking = False
            if self.attack_timer < self.ATTACK_COOLDOWN:
                self.attack_timer += 1
            elif in_attack_range:
                self.isAttacking = True
                self.attack_animation_timer = self.ATTACK_DURATION
                self.attack_timer = 0

        if self.isAttacking and self.rect.colliderect(player.rect):
            if not player.invulnerable:
                player.currHp -= 15
                player.invulnerable = True
                player.invulnerability_timer = 60  # Set the invulnerability timer
                self.isAttacking = False  # Reduce player's health when attacked

        if not self.rect.colliderect(player.rect):
            self.rect.x += self.vel if player.rect.x > self.rect.x else -self.vel
            self.rect.y += self.vel if player.rect.y > self.rect.y else -self.vel
        if player.invulnerability_timer > 0:
            player.invulnerability_timer -= 1
            if player.invulnerability_timer == 0:
                player.invulnerable = False  # Reset invulnerability when timer reaches 0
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
        health_ratio = self.currHp / self.maxHp
        health_bar_width = int(bar_width * health_ratio)
        pygame.draw.rect(win, (255, 0, 0), (self.rect.x + self.width // 2 - bar_width // 2, self.rect.y - 15, bar_width, bar_height))  # Red background
        pygame.draw.rect(win, (0, 255, 0), (self.rect.x + self.width // 2 - bar_width // 2, self.rect.y - 15, health_bar_width, bar_height))  # Green foreground

    def draw_cooldown_bar(self, win):
        bar_width = 75
        bar_height = 5
        cooldown_ratio = self.attack_timer / self.ATTACK_COOLDOWN
        cooldown_bar_width = int(bar_width * cooldown_ratio)
        pygame.draw.rect(win, (128, 128, 128), (self.rect.x + self.width // 2 - bar_width // 2, self.rect.y - 25, bar_width, bar_height))  # Gray background
        pygame.draw.rect(win, (255, 255, 0), (self.rect.x + self.width // 2 - bar_width // 2, self.rect.y - 25, cooldown_bar_width, bar_height))  # Yellow foreground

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

    def draw(self, win, keys):
        if self.currHp <= 0:
            global running
            running = False  # Stop the game if the enemy is dead
            return
        if keys[pygame.K_SPACE]:
            image = pygame.image.load(r"sprites\playerSprites\attack.png")
            image = pygame.transform.scale(image, (self.width * 1.2, self.height * 1.2))  # Scale the image to the player's size
        else:
            image = pygame.image.load(r"sprites\playerSprites\idle.png")
            image = pygame.transform.scale(image, (self.width, self.height))  # Scale the image to the player's size
        if not self.isFacingRight:
            image = pygame.transform.flip(image, True, False)  # Flip the image horizontally if facing left
        
        win.blit(image, (self.x, self.y))
    
    def draw_health_bar(self, win):
        bar_width = 200
        bar_height = 20
        health_ratio = self.currHp / self.maxHp
        health_bar_width = int(bar_width * health_ratio)
        pygame.draw.rect(win, (255, 0, 0), (10, 10, bar_width, bar_height))  # Red background
        pygame.draw.rect(win, (0, 255, 0), (10, 10, health_bar_width, bar_height))  # Green foreground 
    
    @property
    def attack_rect(self):
        if self.isAttacking:
            return self.rect.inflate(self.width // 2, self.height // 2)
        return self.rect.copy()
    
    def move(self, keys):
        if self.attack_cooldown_timer > 0:
            self.attack_cooldown_timer -= 1
        self.isAttacking = keys[pygame.K_SPACE]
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
            self.draw_window(keys=pygame.key.get_pressed())
            self.CLOCK.tick(60)  # Limit the frame rate to 60 FPS
        self.lose_screen()  # Check if the player has lost the game
        pygame.quit()

    def draw_window(self, keys):
        self.WIN.blit(self.bg_image, (0, 0))  # Draw the background image
        self.player.draw(self.WIN, keys)
        self.player.draw_health_bar(self.WIN)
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