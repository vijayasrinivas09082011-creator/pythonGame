import pygame

class RpgGame:
    def __init__(self):
        self.WIDTH = 800
        self.HEIGHT = 500
        self.WIN = pygame.display.set_mode((self.WIDTH, self.HEIGHT))
        self.run = True

    def run_game(self):
        while self.run:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.run = False
        pygame.quit()

if __name__ == "__main__":
    game = RpgGame()
    game.run_game()