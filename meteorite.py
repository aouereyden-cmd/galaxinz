import pygame
import random

class Meteorite(pygame.sprite.Sprite):
    def __init__(self, largeur_ecran, images_meteorites):
        super().__init__()
        
        # Animation
        self.images = images_meteorites
        self.index = 0
        self.image = self.images[self.index]
        self.timer_anim = 0
        
        # Position
        self.rect = self.image.get_rect()
        self.rect.x = random.randint(0, largeur_ecran - self.rect.width)
        self.rect.y = -100 # Commence au-dessus de l'écran
        
        # Mouvement
        self.vitesse_y = random.uniform(3, 7) # Vitesse de chute aléatoire
        self.vitesse_x = random.uniform(-2, 2) # Un peu de dérive sur les côtés
        
        # Dégâts
        self.attack = 15

    def move(self, hauteur_ecran):
        # Animation de la météorite
        self.timer_anim += 1
        if self.timer_anim >= 10: # Change d'image toutes les 5 frames
            self.timer_anim = 0
            self.index = (self.index + 1) % len(self.images)
            self.image = self.images[self.index]
            
        # Mouvement de chute
        self.rect.y += self.vitesse_y
        self.rect.x += self.vitesse_x
        
        # Si elle sort de l'écran, on la détruit
        if self.rect.y > hauteur_ecran:
            self.kill()