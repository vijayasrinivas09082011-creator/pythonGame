import pygame

def draw_bar(win, x, y, width, height, value, max_value, background, foreground):
    ratio = max(0, min(value / max_value, 1))
    fill_width = int(width * ratio)
    pygame.draw.rect(win, background, (x, y, width, height))
    pygame.draw.rect(win, foreground, (x, y, fill_width, height))

class Sprite:
    WIDTH = HEIGHT = 50
    ATTACK_COOLDOWN = 30
    ATTACK_DURATION = 30
    def __init__(self, ScreenWidth, ScreenHeight, x, y, dmg, vel, hp, filepath):
        self.sw = ScreenWidth
        self.sh = ScreenHeight
        self.fp = filepath
        self.rect = pygame.Rect(x, y, self.WIDTH, self.HEIGHT)
        self.x = x
        self.y = y
        self.damage = dmg
        self.vel = vel
        self.maxHp = hp
        self.currHp = hp
        self.isFacing = "right"
        # idle variables
        self.idle_counter = 0;
        self.idle_sprites = []
        for i in range(6):
             self.idle_sprites.append(
                  pygame.transform.scale(
                       pygame.image.load(
                            f"sprites/{self.fp}/idle/idle{i}.png"
                       ), (Sprite.WIDTH, Sprite.HEIGHT)
                    )
                )
        # hurt variabes
        self.hurt_counter = 0
        self.hurt_sprites = []
        self.is_hurt = -1 # -1 = not hurt, 0 = first sprite, 1 = second sprite
        for i in range(2):
               self.hurt_sprites.append(
                  pygame.transform.scale(
                       pygame.image.load(
                            f"sprites/{self.fp}/hrt/hrt{i}.png"
                       ), (Sprite.WIDTH, Sprite.HEIGHT)
                    )
                )  
        # attacking variables
        self.attack_timer = 0
        self.attack_animation_timer = 0
        self.attack_cooldown_timer = 0
        self.isAttacking = False
        self.attacking_sprite = pygame.transform.scale(
            pygame.image.load(
                 f"sprites/{self.fp}/attack.png"),  
                 (self.WIDTH * 1.2, self.HEIGHT * 1.2)
        )
        # invulenrable variables
        self.invulnerable = False
        self.invulnerability_timer = 0

    def move():
         raise NotImplementedError("Method is abstract, Subclass must implement move")
    
    def draw(self, win):
        if self.currHp <= 0:
            return # if sprite has no hp, they will not be drawn
        #if/else chain chooses what sprite of the entity to draw based on what is happening
        if self.isAttacking or self.attack_cooldown_timer == self.ATTACK_COOLDOWN:
            image = self.attacking_sprite 
        elif self.is_hurt > -1:
                self.is_hurt += 0.1
                if int(self.is_hurt) >= 2:
                    self.is_hurt = -1
                image = self.hurt_sprites[int(self.is_hurt)]
        else:
            image = self.idle_sprites[int(self.idle_counter)]
            self.idle_counter += 0.1
            self.idle_counter %= len(self.idle_sprites)  #resets counter to a low integer to not waste storage(i think thats how it works)
        if not self.isFacing == "right":
            image = pygame.transform.flip(image, True, False)  #makes sure player is facing right direction  
        win.blit(image, (self.x, self.y))
        self.draw_health_bar(win)
        self.draw_cooldown_bar(win)


    def take_damage(self, amount):
            self.currHp -= amount
            self.is_hurt = 0
            if self.currHp <= 0:
                self.currHp = 0  # Ensure health doesn't go below 0 
                return True  # Entity is dead
            return False  # Entity is still alive

    def draw_health_bar(self, win):
            bar_width = 75
            bar_height = 10
            x = self.rect.x + self.WIDTH // 2 - bar_width // 2
            draw_bar(win, x, self.rect.y - 15, bar_width, bar_height, self.currHp, self.maxHp, (255, 0, 0), (0, 255, 0))
    
    def draw_cooldown_bar(self, win):
        bar_width = 75
        bar_height = 5
        x = self.rect.x + self.WIDTH // 2 - bar_width // 2
        draw_bar(win, x, self.rect.y - 25, bar_width, bar_height, self.attack_timer, self.ATTACK_COOLDOWN, (128, 128, 128), (255, 255, 0))

    @property
    def x(self):
        return self.rect.x
    @property
    def y(self):
        return self.rect.y
    @x.setter
    def x(self, value):
        can_go_right = value <= self.sw - (self.WIDTH)
        can_go_left = value >= 0
        if can_go_left and can_go_right:
            self.rect.x = value
    @y.setter
    def y(self, value):
        can_go_down = value <= self.sh - (self.HEIGHT)
        can_go_up = value >= 0
        if can_go_down and can_go_up:
            self.rect.y = value


    