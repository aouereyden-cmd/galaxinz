

try:
    import pygame
    import traceback
    
    class Explosion(pygame.sprite.Sprite):
        def __init__(self, x, y, images_explosions):
            super().__init__()
            
            #récupère la liste des 6 images qu'on va lui donner
            self.images = images_explosions
            
            #commence par l'image n°0 (la première de la liste)
            self.index = 0
            self.image = self.images[self.index]
            
            #place l'explosion exactement là où l'ennemi est mort
            self.rect = self.image.get_rect()
            self.rect.center = (x, y)
            
            #chrono pour ne pas changer d'image à chaque image du jeu (60 fois/sec)
            self.timer = 0
            self.vitesse_animation = 5
            
            
        def update(self):
            self.timer += 1
            
            
            # Si le chrono atteint 5
            if self.timer >= self.vitesse_animation:
                self.timer = 0
                self.index += 1
                
                # Si on a dépassé la dernière image
                if self.index >= len(self.images):
                    self.kill()
                else:
                    center = self.rect.center
                    self.image = self.images[self.index]
                    self.rect = self.image.get_rect()
                    self.rect.center = center
    
except Exception:
    with open("/storage/emulated/0/1_galaxinz/error.txt","w") as f:
        traceback.print_exc(file=f)
