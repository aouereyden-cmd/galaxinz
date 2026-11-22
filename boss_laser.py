
try:
    import pygame
    import traceback
    
    # definir la class des projectiles du joueur
    class BossLaser(pygame.sprite.Sprite):
        
        def __init__(self, x, y):
            super().__init__()
            self.velocity = 6
        
            # crée un rectangle rouge pour le laser du boss
            self.image = pygame.Surface((3, 60))
            self.image.fill((255, 50, 50)) # Rouge
        
            self.rect = self.image.get_rect()
            self.rect.centerx = x
            self.rect.y = y
        
        def move(self, hauteur_ecran):
            self.rect.y += self.velocity
            if self.rect.y > hauteur_ecran:
                self.kill()
    
except Exception:
    with open("/storage/emulated/0/1_galaxinz/error.txt","w") as f:
        traceback.print_exc(file=f)