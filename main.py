import pygame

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
        pygame.display.update()  # Update the display

    def check_movement(self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT] and self.player.x > 0:
            self.player.x -= self.playerVel
        if keys[pygame.K_RIGHT] and self.player.x < self.WIDTH - self.playerWidth:
            self.player.x += self.playerVel
        if keys[pygame.K_UP] and self.player.y > 0:
            self.player.y -= self.playerVel
        if keys[pygame.K_DOWN] and self.player.y < self.HEIGHT - self.playerHeight:
            self.player.y += self.playerVel

if __name__ == "__main__":
    game = RpgGame()
    game.run_game()