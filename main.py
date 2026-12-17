from player import Player
from enemy import Enemy
import pygame
import random

pygame.font.init()
running = True


class RpgGame:
    def __init__(self):
        self.WIDTH = 800
        self.HEIGHT = 500
        self.WIN = pygame.display.set_mode((self.WIDTH, self.HEIGHT))
        self.CLOCK = pygame.time.Clock()
        self.bg_image = pygame.image.load(r"sprites\bg.jpg")
        self.bg_image = pygame.transform.scale(self.bg_image, (self.WIDTH, self.HEIGHT))
        self.player = Player(self.WIDTH // 2 - Player.WIDTH // 2, self.HEIGHT // 2 - Player.HEIGHT // 2)
        self.enemies = [ Enemy(100, 100), Enemy(700, 400) ]

    def run_game(self): 
        global running
        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
            self.check_movement()
            self.draw_window()
            if self.player.currHp <= 0:
                running = False
            self.CLOCK.tick(60)# Limit the frame rate to 60 FPS
        if self.player.currHp < 0:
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

    def spawn_enemies(self):
            while True:
                x = random.randint(0, self.WIDTH)
                y = random.randint(0, self.HEIGHT)
                nearPlayerX = abs(self.player.x - x) < 50
                nearPlayerY  = abs(self.player.y - y) < 50
                if not nearPlayerX and not nearPlayerY:
                    self.enemies.append(Enemy(x,y))
                    break;

    def lose_screen(self):
        font = pygame.font.SysFont("comicsans", 50)
        text = font.render("You Lost!", True, (255, 0, 0))
        self.WIN.blit(text, (self.WIDTH // 2 - text.get_width() // 2, self.HEIGHT // 2 - text.get_height() // 2))
        pygame.display.update()
        pygame.time.delay(3000)  # Display the lose screen for 3 seconds

if __name__ == "__main__":
    game = RpgGame()
    game.run_game()