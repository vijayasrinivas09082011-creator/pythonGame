import pygame

class Enemy:
    def __init__(self, x, y, width, height):
        self.rect = pygame.Rect(x, y, width, height)
        self.vel = 2  # Enemy speed
    def draw(self, win):
        pygame.draw.rect(win, (0, 255, 0), self.rect)  # Draw the enemy as a green rectangle


class RpgGame:
    def __init__(self):
        self.WIDTH = 800
        self.HEIGHT = 500
        self.WIN = pygame.display.set_mode((self.WIDTH, self.HEIGHT))
        self.run = True
        self.CLOCK = pygame.time.Clock()

        self.playerHeight = 20
        self.playerWidth = 20
        self.playerX = self.WIDTH // 2 - self.playerWidth // 2
        self.playerY = self.HEIGHT // 2 - self.playerHeight // 2
        self.playerVel = 5
        self.player = pygame.Rect(self.playerX, self.playerY, self.playerWidth, self.playerHeight)
        self.enemies = [ Enemy(100, 100, 20, 20), Enemy(700, 400, 20, 20) ]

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
        pygame.draw.rect(self.WIN, (255, 0, 0), self.player)  # Draw the player as a red rectangle
        for enemy in self.enemies:
            enemy.draw(self.WIN)
        pygame.display.update()  # Update the display

    def check_movement(self):
        keys = pygame.key.get_pressed()
        self.move_player(keys)
        self.move_enemies()
        
    def move_player(self, keys):
        if keys[pygame.K_LEFT] and self.player.x - self.playerVel > 0:  # Move left
            self.player.x -= self.playerVel
        if keys[pygame.K_RIGHT] and self.player.x + self.playerVel + self.player.width < self.WIDTH:  # Move right
            self.player.x += self.playerVel
        if keys[pygame.K_UP] and self.player.y - self.playerVel > 0:  # Move up
            self.player.y -= self.playerVel
        if keys[pygame.K_DOWN] and self.player.y + self.playerVel + self.player.height < self.HEIGHT:  # Move down
            self.player.y += self.playerVel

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