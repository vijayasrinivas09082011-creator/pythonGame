import pygame
from game_utils import Sprite


class Player(Sprite):
    def __init__(self, ScreenWidth, ScreenHeight, x, y):
        super().__init__(
            ScreenWidth=ScreenWidth,
            ScreenHeight=ScreenHeight,
            x=x,
            y=y,
            dmg=20,
            filepath="playerSprites",
            hp=8 * 15,
            vel=5,
        )
        # hp is 8 enemy attacks
        self.dash_cooldown = 15
        self.dash_timer = 0
        self.dash_distance = 25
        self.dash_duration = 15
        self.curr_dash_duration = 0
        self.dash_dir = (0, 0)
        self.attack_has_hit = False
        self.ATTACK_DURATION = 25
        self.ATTACK_COOLDOWN = 50
        self.prev_left_click = False
        self.possible_directions = {
            "right": (1, 0),
            "left": (-1, 0),
            "up": (0, -1),
            "down": (0, 1),
        }
        self.isDashing = False

    @property
    def attack_rect(self):
        if self.isAttacking:
            return self.rect.inflate(
                super().WIDTH * 1.7, super().HEIGHT * 1.1
            )  # make player attack range larger so its possible for player to hit enemies without being hit
        return self.rect.copy()

    def move(self, keys):
        self.attack()
        if keys[pygame.K_a] or keys[pygame.K_LEFT]:  # Move left
            self.x -= self.vel
            self.isFacing = "left"
        if keys[pygame.K_d] or keys[pygame.K_RIGHT]:  # Move right
            self.x += self.vel
            self.isFacing = "right"
        if keys[pygame.K_w] or keys[pygame.K_UP]:  # Move up
            self.y -= self.vel
            self.isFacing = "up"
        if keys[pygame.K_s] or keys[pygame.K_DOWN]:  # Move down
            self.y += self.vel
            self.isFacing = "down"
        self.dash(keys)
        self.dash_timer -= 1 if self.dash_timer == 1 else 0

    def attack(self):
        left_click = pygame.mouse.get_pressed()[0]
        just_clicked = left_click and not self.prev_left_click
        self.prev_left_click = left_click

        if self.attack_cooldown_timer > 0:
            self.attack_cooldown_timer -= 1
            self.attack_timer = self.ATTACK_COOLDOWN - self.attack_cooldown_timer

        if self.attack_animation_timer > 0:
            self.attack_animation_timer -= 1
            self.isAttacking = self.attack_animation_timer > 0
        elif just_clicked and self.attack_cooldown_timer == 0:
            self.isAttacking = True
            self.attack_animation_timer = self.ATTACK_DURATION
            self.attack_cooldown_timer = self.ATTACK_COOLDOWN
            self.attack_timer = 0
            self.attack_has_hit = False
        else:
            self.isAttacking = False

    def dash(self, keys):
        if (
            keys[pygame.K_SPACE]
            and self.dash_timer == 0
            and self.curr_dash_duration == 0
            and not self.isDashing
        ):
            # dash just started
            self.dash_dir = self.possible_directions.get(self.isFacing)
            self.curr_dash_duration = self.dash_duration
            self.isDashing = True
            self.dash_timer = self.dash_cooldown
            self.invulnerable = True

        if self.isDashing:
            self.x += self.dash_dir[0] * 5
            self.y += self.dash_dir[1] * 5
            self.curr_dash_duration -= 1
            if self.curr_dash_duration < 0:  # dash is over
                self.curr_dash_duration = 0
                self.isDashing = False
                self.dash_dir = (0, 0)
                self.invulnerable = False
        # go through the dash frames
        elif self.dash_timer > 0:
            self.dash_timer -= 1
