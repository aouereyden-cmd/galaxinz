try:
    
    import pygame
    import random
    import traceback
    import math

    # classe des ennemies
    class Ennemy(pygame.sprite.Sprite):
       
       # définir le constructeur de la classe ennemy 
        def __init__(self, large, hauteur, images_chargees):
            super().__init__()
            
            self.large = large
            self.hauteur = hauteur
            
            # les propriétées du joueur
            self.attack = 20
            self.velocity = random.uniform(1.5, 4.5)
             # vie du joueur
            self.life_ennemy = 100
            self.life_ennemy_max = 100          
            
            self.image = random.choice(images_chargees)
            self.rect = self.image.get_rect()
            self.rect.x = random.randint(0, (large * 2)-self.image.get_width())
            self.rect.y = random.randint(-300, -20)
            
            # Variables pour le zigzag
            self.compteur_zigzag = random.randint(0, 100) # Un point de départ aléatoire
            self.vitesse_zigzag = random.uniform(0.05, 0.1) # La vitesse du zigzag
            self.amplitude = random.randint(30, 100) # L'écart du zigzag
            self.x_origine = self.rect.x 
        
        def life_ennemy_bar(self, surface):
            ratio = self.life_ennemy / self.life_ennemy_max
            
            # si le joueur meurt en dessine rien
            if ratio <= 0:
                ratio = 0
                
            # taille de la barre de vie
            bar_width = self.rect.width
            bar_height = 10
               
            # position de barre
            pos_x = self.rect.x
            pos_y = self.rect.y - 15 
            
            # fond de la barre           
            pygame.draw.rect(surface, (100, 0, 0), (pos_x, pos_y, bar_width, bar_height))
            
            # barre de vie restante
            pygame.draw.rect(surface, (0, 200, 0), (pos_x, pos_y, bar_width * ratio, bar_height))
              
        def move_ennemy(self):
            
           self.rect.y += self.velocity
           
           #  zigzague
           self.compteur_zigzag += self.vitesse_zigzag
           self.rect.x = self.x_origine + math.sin(self.compteur_zigzag) * self.amplitude
           
           if self.rect.y > self.hauteur:
               self.kill()
            
        
except Exception:
    with open("/storage/emulated/0/1_galaxinz/error.txt","w") as f:
        traceback.print_exc(file=f)