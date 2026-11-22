import pygame

# classe des bonus
class Bonus(pygame.sprite.Sprite):
    def __init__(self, x, y, image, type_bonus="vie"):
        super().__init__()
        self.image = image
        self.rect = self.image.get_rect()
        self.rect.center = (x, y)
        self.velocity = 2
        self.type = type_bonus
        
    def move_bonus(self, screen_height):
        self.rect.y += self.velocity
        
        if self.rect.y > screen_height:
            self.kill()