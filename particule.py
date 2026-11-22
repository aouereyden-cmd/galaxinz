import pygame
import math
import random

class Particule(pygame.sprite.Sprite):
    def __init__(self, largeur_ecran, hauteur_ecran):
        super().__init__()
        # Une particule est un petit rectangle ou cercle
        self.image = pygame.Surface((random.randint(1, 3), random.randint(1, 3)))
        self.image.fill((255, 255, 255)) # Blanc
        
        self.rect = self.image.get_rect()
        self.rect.x = random.randint(0, largeur_ecran)
        self.rect.y = random.randint(-hauteur_ecran, 0)
        
        self.velocity = random.uniform(2, 6) # Vitesse aléatoire
        
    def move(self, hauteur_ecran):
        self.rect.y += self.velocity
        if self.rect.y > hauteur_ecran:
            self.kill()
            
class Debris(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        # Une petite particule de 5x5 pixels
        self.image = pygame.Surface((5, 5))
        # Couleur aléatoire (orange, jaune, rouge)
        couleur = random.choice([(255, 100, 0), (255, 200, 0), (255, 50, 0)])
        self.image.fill(couleur)
        
        self.rect = self.image.get_rect()
        self.rect.center = (x, y)
        
        # Direction aléatoire (angle entre 0 et 360 degrés)
        angle = random.uniform(0, 2 * math.pi)
        vitesse = random.uniform(2, 6)
        
        # On calcule la vitesse en X et Y avec la trigonométrie
        self.vx = math.cos(angle) * vitesse
        self.vy = math.sin(angle) * vitesse
        
        # Durée de vie (en frames)
        self.duree_vie = random.randint(20, 40)

    def update(self):
        # On déplace la particule
        self.rect.x += self.vx
        self.rect.y += self.vy
        
        # On la ralentit un peu (friction)
        self.vx *= 0.95
        self.vy *= 0.95
        
        # On réduit sa durée de vie
        self.duree_vie -= 1
        if self.duree_vie <= 0:
            self.kill()           
