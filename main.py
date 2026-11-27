import pygame

d = 50

class Enemy:
    width = height = d
    def __init__(self, x, y):
        self.rect = pygame.Rect(x, y, self.width, self.height)
        self.vel = 2  # Enemy speed
    def draw(self, win):
        pygame.draw.rect(win, (0, 255, 0), self.rect)  # Draw the enemy as a green rectangle

class Player:
    width = height = d
    def __init__(self, x, y):
        self.rect = pygame.Rect(x, y, self.width, self. height)
        self.vel = 5  # Player speed
        self.x = x
        self.y = y
        self.isFacingRight = True  # Track the direction the player is facing
    def draw(self, win):
        image = pygame.image.load("sprites\playerSprites\idle.png")
        if not self.isFacingRight:
            image = pygame.transform.flip(image, True, False)  # Flip the image horizontally if facing left
        win.blit(image, (self.x, self.y))  # Draw the player as a red rectangle 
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
        self.run = True
        self.CLOCK = pygame.time.Clock()

        self.player = Player(self.WIDTH // 2 - Player.width // 2, self.HEIGHT // 2 - Player.height // 2)
        self.enemies = [ Enemy(100, 100), Enemy(700, 400) ]

    def run_game(self):
        while self.run:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.run = False
            self.check_movement()
            self.draw_window()
            self.CLOCK.tick(60)  # Limit the frame rate to 60 FPS
        pygame.quit()

    def draw_window(self):
        self.WIN.fill((0, 0, 0))  # Fill the window with black color
        self.player.draw(self.WIN)
        for enemy in self.enemies:
            enemy.draw(self.WIN)
        pygame.display.update()  # Update the display

    def check_movement(self):
        keys = pygame.key.get_pressed()
        self.move_player(keys)
        self.move_enemies()
        
    def move_player(self, keys):
        if keys[pygame.K_LEFT] and self.player.x - self.player.vel > 0:  # Move left
            self.player.x -= self.player.vel
            self.player.isFacingRight = False
        if keys[pygame.K_RIGHT] and self.player.x + self.player.vel + self.player.width < self.WIDTH:  # Move right
            self.player.x += self.player.vel
            self.player.isFacingRight = True
        if keys[pygame.K_UP] and self.player.y - self.player.vel > 0:  # Move up
            self.player.y -= self.player.vel
        if keys[pygame.K_DOWN] and self.player.y + self.player.vel + self.player.height < self.HEIGHT:  # Move down
            self.player.y += self.player.vel

    def move_enemies(self):
        for enemy in self.enemies:
            if self.player.x < enemy.rect.x:
                enemy.rect.x -= enemy.vel
            else:
                enemy.rect.x += enemy.vel
            if self.player.y < enemy.rect.y:
                enemy.rect.y -= enemy.vel
            else:
                enemy.rect.y += enemy.vel
            

if __name__ == "__main__":
    game = RpgGame()
    game.run_game()