import pygame


class StartScreen:
    def __init__(self, win, width, height, background, help_image):
        self.win = win
        self.width = width
        self.height = height
        self.background = background
        self.help_image = help_image
        self.isDone = False
        self.showing_help = False

        self.title_font = pygame.font.SysFont("comicsans", 48)
        self.button_font = pygame.font.SysFont("comicsans", 30)
        self.help_font = pygame.font.SysFont("comicsans", 20)

        button_width = 250
        button_height = 60
        self.play_button = pygame.Rect(
            width // 2 - button_width // 2,
            height // 2 - 10,
            button_width,
            button_height,
        )
        self.help_button = pygame.Rect(
            width // 2 - button_width // 2,
            height // 2 + 70,
            button_width,
            button_height,
        )
        self.back_button = pygame.Rect(20, 20, 110, 42)

    def handle_event(self, event):
        if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            if self.showing_help:
                self.showing_help = False
            return

        if event.type != pygame.MOUSEBUTTONDOWN or event.button != 1:
            return

        if self.showing_help:
            if self.back_button.collidepoint(event.pos):
                self.showing_help = False
        elif self.play_button.collidepoint(event.pos):
            self.isDone = True
        elif self.help_button.collidepoint(event.pos):
            self.showing_help = True

    def draw(self):
        self.win.blit(self.background, (0, 0))

        if self.showing_help:
            self._draw_help()
        else:
            self._draw_menu()

        pygame.display.update()

    def _draw_menu(self):
        title = self.title_font.render("Python Game", True, (255, 255, 255))
        self.win.blit(
            title,
            (self.width // 2 - title.get_width() // 2, self.height // 4),
        )
        self._draw_button(self.play_button, "Play", (45, 145, 75))
        self._draw_button(self.help_button, "How to Play", (55, 105, 175))

    def _draw_help(self):
        title = self.title_font.render("How to Play", True, (255, 255, 255))
        self.win.blit(
            title,
            (self.width // 2 - title.get_width() // 2, 20),
        )
        image_rect = self.help_image.get_rect(
            center=(self.width // 2, self.height // 2 - 5)
        )
        self.win.blit(self.help_image, image_rect)
        self._draw_button(self.back_button, "Back", (70, 70, 70))

        first_hint = self.help_font.render(
            "During the game, click the pause button",
            True,
            (255, 255, 255),
        )
        second_hint = self.help_font.render(
            "in the top-right corner to see these instructions again.",
            True,
            (255, 255, 255),
        )
        self.win.blit(
            first_hint,
            (self.width // 2 - first_hint.get_width() // 2, self.height - 70),
        )
        self.win.blit(
            second_hint,
            (self.width // 2 - second_hint.get_width() // 2, self.height - 42),
        )

    def _draw_button(self, rect, label, color):
        pygame.draw.rect(self.win, color, rect)
        text = self.button_font.render(label, True, (255, 255, 255))
        self.win.blit(
            text,
            (
                rect.centerx - text.get_width() // 2,
                rect.centery - text.get_height() // 2,
            ),
        )
