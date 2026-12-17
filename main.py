from player import Player
from enemy import Enemy
import pygame
import random
pygame.font.init()
running = True


class Game:
    def __init__(self):
        self.WIDTH = 800
        self.HEIGHT = 500        
        self.WIN = pygame.display.set_mode((self.WIDTH, self.HEIGHT))
        self.CLOCK = pygame.time.Clock()
        self.currRound = 1
        self.round_going_on = True
        self.font = pygame.font.SysFont("comicsans", 50)
        self.smallFont = pygame.font.SysFont("comicsans", 20)

        self.bg_image = pygame.image.load(r"sprites\bg.jpg")
        self.bg_image = pygame.transform.scale(self.bg_image, (self.WIDTH, self.HEIGHT))
        self.player = Player(self.WIDTH // 2 - Player.WIDTH // 2, self.HEIGHT // 2 - Player.HEIGHT // 2)
        self.enemies = [ Enemy(100, 100), Enemy(700, 400) ]

        self.apples = []
        self.apple_sprite = pygame.transform.scale(
            pygame.image.load("sprites/apple.png"),
            (20,20)
        )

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
                self.lose_screen()
            self.CLOCK.tick(60)# Limit the frame rate to 60 FPS
        pygame.quit()

    @staticmethod
    def spawn_apple(): 
        return random.random() > 0.6;

    def draw_window(self):
        self.WIN.blit(self.bg_image, (0, 0))  # Draw the background image
        self.player.draw(self.WIN)
        self.player.draw_health_bar(self.WIN)
        self.player.draw_cooldown_bar(self.WIN)
        self.spawn_enemies_for_round()
        for enemy in self.enemies:
            if enemy.currHp <= 0:  # Only draw the enemy if it's alive
                self.enemies.remove(enemy)
                if Game.spawn_apple():
                    self.apples.append(
                        {
                            "x" : enemy.x, 
                            "y" : enemy.y}
                    )
            else:
                enemy.draw(self.WIN)
        self.draw_apples(self.WIN)
        pygame.display.update()
        self.display_round()  # Update the display

    def draw_apples(self, win):
        for apple in self.apples:
            nearPlayer = ( (self.player.y - apple["y"]) ** 2 + (self.player.x - apple["x"]) ** 2) ** 0.5 < 10
            if not nearPlayer:
                win.blit(self.apple_sprite, (
                    apple["x"], 
                    apple["y"]))
            else:
                self.apples.remove(apple)
                self.player.currHp = self.player.currHp + 10
                if (self.player.currHp > self.player.maxHp):
                    self.player.currHp = self.player.maxHp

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
                nearPlayer = ( (self.player.x - x) ** 2 +  (self.player.y - y) ** 2) ** 0.5 < 50
                nearPlayerX = abs(self.player.x - x) < 50
                nearPlayerY  = abs(self.player.y - y) < 50
                if not nearPlayerX and not nearPlayerY:
                    self.enemies.append(Enemy(x,y))
                    break;

    def spawn_enemies_for_round(self):
        self.check_round_over()
        if (self.round_going_on):
            return
        enemiesToSpawn = self.get_enemies_by_round(self.currRound)
        for i in range(enemiesToSpawn):
            self.spawn_enemies()
        self.round_going_on = True

    def lose_screen(self):        
        text = self.font.render(f"You Lost on Round {self.currRound}!", True, (255, 0, 0))
        self.WIN.blit(text, (self.WIDTH // 2 - text.get_width() // 2, self.HEIGHT // 2 - text.get_height() // 2))
        pygame.display.update()
        pygame.time.delay(3000)  # Display the lose screen for 3 seconds

    def check_round_over(self):
        if self.enemies == []:
            self.currRound += 1
            self.round_going_on = False

    def display_round(self):
        roundTxt = self.smallFont.render(f"Current Round: {self.currRound}", True, (0,0,0))
        self.WIN.blit(roundTxt, (10,10))
        pygame.display.update()

    def get_enemies_by_round(self, roundNum):
        return round(1.17857 * roundNum + 0.571429)

if __name__ == "__main__":
    game = Game()
    game.run_game()
