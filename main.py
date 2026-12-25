import asyncio
import random
import pygame
from player import Player
from enemy import Enemy
from start_screen import StartScreen

pygame.font.init()
running = True


class Game:
    def __init__(self):
        self.is_running = True
        self.WIDTH = 800
        self.HEIGHT = 500
        self.WIN = pygame.display.set_mode((self.WIDTH, self.HEIGHT))
        self.CLOCK = pygame.time.Clock()
        self.currRound = 1
        self.round_going_on = False
        self.font = pygame.font.SysFont("comicsans", 50)
        self.smallFont = pygame.font.SysFont("comicsans", 20)

        self.bg_image = pygame.image.load("sprites/bg.jpg")
        self.bg_image = pygame.transform.scale(self.bg_image, (self.WIDTH, self.HEIGHT))
        self.player = Player(
            ScreenWidth=self.WIDTH,
            ScreenHeight=self.HEIGHT,
            x=self.WIDTH // 2 - Player.WIDTH // 2,
            y=self.HEIGHT // 2 - Player.HEIGHT // 2,
        )
        self.enemies = []
        self.apples = []
        self.apple_sprite = pygame.transform.scale(
            pygame.image.load("sprites/apple.png"),
            (20, 20),
        )

        self.pause_button = pygame.Rect(self.WIDTH - 50, 25, 25, 25)
        self.pause_button_sprite = pygame.transform.scale(
            pygame.image.load("sprites/pause_button.png").convert_alpha(),
            (25, 25),
        )
        self.play_button_sprite = pygame.transform.scale(
            pygame.image.load("sprites/play_button.png").convert_alpha(),
            (25, 25),
        )

        self.start_countdown_happening = False
        self.is_paused = False
        self.help_screen = pygame.transform.scale(
            pygame.image.load("sprites/howToPlay.png"),
            (self.WIDTH // 1.5, self.HEIGHT // 1.5),
        )
        self.start_menu = StartScreen(
            self.WIN,
            self.WIDTH,
            self.HEIGHT,
            self.bg_image,
            self.help_screen,
        )

    async def run_game(self):
        self.start_menu.draw()
        while self.is_running and not self.start_menu.isDone:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.is_running = False
                    break
                self.start_menu.handle_event(event)
            if self.is_running and not self.start_menu.isDone:
                self.start_menu.draw()
                self.CLOCK.tick(60)
            await asyncio.sleep(0)

        if self.is_running and self.start_menu.isDone:
            await self.start_countdown(("3", "2", "1", "Start"))

        while self.is_running:
            events = pygame.event.get()
            await self.game_loop(events)
            await asyncio.sleep(0)
        pygame.quit()

    async def start_countdown(self, msg):
        for count in msg:
            if count == "1" or count == "Start":
                await self.draw_window()
            else:
                self.WIN.blit(self.bg_image, (0, 0))
            text = self.font.render(count, True, (255, 0, 0))
            self.WIN.blit(
                text,
                (
                    self.WIDTH // 2 - text.get_width() // 2,
                    self.HEIGHT // 2 - text.get_height() // 2,
                ),
            )
            pygame.display.update()
            await asyncio.sleep(1)

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.is_running = False
                    return

    async def game_loop(self, events):
        for event in events:
            if event.type == pygame.QUIT:
                self.is_running = False
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if self.pause_button.collidepoint(event.pos):
                    self.is_paused = not self.is_paused
                    continue
        if self.is_paused:
            self.draw_pause_screen()
        else:
            self.check_movement()
            await self.draw_window()
            if self.player.currHp <= 0:
                self.is_running = False
                await self.lose_screen()
        self.CLOCK.tick(60)

    def draw_pause_screen(self):
        text = self.font.render("Paused", True, (255, 255, 255))
        tw = text.get_width()
        th = text.get_height() + self.help_screen.get_height()
        self.WIN.blit(
            text,
            (self.WIDTH // 2 - tw // 2, self.HEIGHT // 2 - th // 2),
        )
        self.WIN.blit(
            self.help_screen,
            (
                self.WIDTH // 2 - self.help_screen.get_width() // 2,
                self.HEIGHT // 2 - th // 4,
            ),
        )
        self.WIN.blit(self.play_button_sprite, self.pause_button.topleft)
        pygame.display.update()

    @staticmethod
    def spawn_apple():
        return random.random() > 0.6

    async def draw_window(self):
        self.WIN.blit(self.bg_image, (0, 0))  # Draw the background image
        self.player.draw(self.WIN)
        self.player.draw_health_bar(self.WIN)
        self.player.draw_cooldown_bar(self.WIN)
        await self.spawn_enemies_for_round()
        for enemy in self.enemies[:]:
            if enemy.currHp <= 0:  # Only draw the enemy if it's alive
                self.enemies.remove(enemy)
                if Game.spawn_apple():
                    self.apples.append(
                        {
                            "x": enemy.x,
                            "y": enemy.y,
                        }
                    )
            else:
                enemy.draw(self.WIN)
        self.draw_apples(self.WIN)
        self.WIN.blit(self.pause_button_sprite, self.pause_button.topleft)
        pygame.display.update()
        self.display_round()  # Update the display

    def draw_apples(self, win):
        for apple in self.apples[:]:
            nearPlayer = (
                (self.player.y - apple["y"]) ** 2 + (self.player.x - apple["x"]) ** 2
            ) ** 0.5 < 20
            if not nearPlayer:
                win.blit(self.apple_sprite, (apple["x"], apple["y"]))
            else:
                self.apples.remove(apple)
                self.player.currHp = self.player.currHp + 10
                if self.player.currHp > self.player.maxHp:
                    self.player.currHp = self.player.maxHp

    def check_movement(self):
        keys = pygame.key.get_pressed()
        self.player.move(keys)
        self.move_enemies()

    def move_enemies(self):
        for enemy in self.enemies:
            enemy.move(self.player)

    def spawn_enemy(self):
        while True:
            x = random.randint(0, self.WIDTH)
            y = random.randint(0, self.HEIGHT)
            nearPlayer = (
                (self.player.x - x) ** 2 + (self.player.y - y) ** 2
            ) ** 0.5 < 50
            if not nearPlayer:
                return Enemy(self.WIDTH, self.HEIGHT, x, y)

    async def spawn_enemies_for_round(self):
        await self.check_round_over()
        if self.round_going_on:
            return
        enemiesToSpawn = self.get_enemies_by_round(self.currRound)
        for i in range(enemiesToSpawn):
            self.enemies.append(self.spawn_enemy())
        self.round_going_on = True

    async def lose_screen(self):
        text = self.font.render(
            f"You Lost on Round {self.currRound}!", True, (255, 0, 0)
        )
        self.WIN.blit(
            text,
            (
                self.WIDTH // 2 - text.get_width() // 2,
                self.HEIGHT // 2 - text.get_height() // 2,
            ),
        )
        pygame.display.update()
        await asyncio.sleep(3)  # Display the lose screen for 3 seconds

    async def check_round_over(self):
        if self.enemies == [] and self.round_going_on:
            self.currRound += 1
            self.round_going_on = False
            await self.start_countdown((f"Start Round {self.currRound}",))

    def display_round(self):
        roundTxt = self.smallFont.render(
            f"Current Round: {self.currRound}", True, (0, 0, 0)
        )
        self.WIN.blit(roundTxt, (10, 10))
        pygame.display.update()

    def get_enemies_by_round(self, roundNum):
        return round(1.17857 * roundNum + 0.571429)  # desmos regression


async def main():
    game = Game()
    await game.run_game()


if __name__ == "__main__":
    asyncio.run(main())
