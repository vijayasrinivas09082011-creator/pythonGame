from game_utils import Sprite

class Enemy(Sprite):
    ATTACK_COOLDOWN = 45
    ATTACK_DURATION = 30
    def __init__(self, ScreenHeight, ScreeWidth, x, y):
        super().__init__(ScreenHeight=ScreenHeight, ScreenWidth= ScreeWidth, 
                         x = x,y = y,
                         dmg=15, vel=2.5, hp = 25, filepath="enemySprites")
    
    def move(self, player):
        self.attack(player)
        self.hit_player(player)

        if not self.rect.colliderect(player.rect): # if the enemy can still move to get to the player, this makes sure it moves toward the player
            self.rect.x += self.vel if player.rect.x > self.rect.x else -self.vel
            self.rect.y += self.vel if player.rect.y > self.rect.y else -self.vel


    def hit_player(self, player):
        hitPlayer = self.isAttacking and self.rect.colliderect(player.rect) and not player.invulnerable 
        # checks if player was hit while they were not invulnerable
        if (hitPlayer):
            player.take_damage(self.damage)
            player.is_hurt = 0
            player.invulnerable = True
            player.invulnerability_timer = 60
            self.isAttacking = False
        if player.invulnerability_timer > 0: #this makes sure enemies can not spam attack the player all at once
            player.invulnerability_timer -= 1
            player.invulnerable = player.invulnerability_timer > 0
    
    def attack(self, player):
        in_attack_range = self.rect.inflate(super().WIDTH, super().HEIGHT).colliderect(player.rect) #checks if player is in enemy attacking range
        if player.isAttacking and not player.attack_has_hit and self.rect.colliderect(player.attack_rect): # checks if the enemy was hit by the player
            self.take_damage(player.damage)
            player.attack_has_hit = True
        self.isFacing = "right" if player.rect.x >= self.rect.x else "left"

        if self.attack_animation_timer: 
            # this lets the program know how long the enemy is attacking and how long it needs to use attack sprite over an idle sprite
            self.attack_animation_timer -= 1
            self.isAttacking = in_attack_range and self.attack_animation_timer > 0
        elif self.attack_timer == self.ATTACK_COOLDOWN: # this checks if the enemy can attack again
            self.isAttacking = in_attack_range 
            if self.isAttacking: # if the enemy can attack and is in range of the player, it will attack and reset its cooldown
                self.attack_animation_timer = super().ATTACK_DURATION
                self.attack_timer = 0
        else:
            self.isAttacking = False
            self.attack_timer += 1 # this ensures the enemy can eventually attack again

    def take_damage(self, amount):
        self.currHp -= amount
        self.is_hurt = 0
        if self.currHp <= 0:
            self.currHp = 0  # Ensure health doesn't go below 0 
            return True  # Enemy is dead
            # Handle enemy death here (e.g., remove from game, play animation, etc.)
        return False  # Enemy is still alive

