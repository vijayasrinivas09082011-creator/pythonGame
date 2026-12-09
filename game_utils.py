import pygame

d = 50


def draw_bar(win, x, y, width, height, value, max_value, background, foreground):
    ratio = max(0, min(value / max_value, 1))
    fill_width = int(width * ratio)
    pygame.draw.rect(win, background, (x, y, width, height))
    pygame.draw.rect(win, foreground, (x, y, fill_width, height))
