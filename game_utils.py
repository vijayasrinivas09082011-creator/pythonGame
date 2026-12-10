import pygame

def draw_bar(win, x, y, width, height, value, max_value, background, foreground):
    ratio = max(0, min(value / max_value, 1))
    fill_width = int(width * ratio)
    pygame.draw.rect(win, background, (x, y, width, height))
    pygame.draw.rect(win, foreground, (x, y, fill_width, height))

class Sprite:
    WIDTH = HEIGHT = 50
    def __init__(self, x, y,filepath):
        self.fp = filepath
        self.rect = pygame.Rect(x, y, self.width, self.height)
        self.x = x
        self.y = y    

    def move():
         raise NotImplementedError("Method is abstract, Subclass must implement move")
    

    @property
    def x(self):
            return self.rect.x
    @property
    def y(self):
        return self.rect.y
    @x.setter
    def x(self, value):
        self.rect.x = value
    @y.setter
    def y(self, value):
        self.rect.y = value