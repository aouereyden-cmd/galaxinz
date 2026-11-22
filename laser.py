
try:
    import pygame
    import traceback
    
    # definir la class des projectiles du joueur
    class Laser(pygame.sprite.Sprite):
        
        # definir le constructeur de notre jeu
        def __init__(self, player, offset_x=0):
            super().__init__()
            
            self.velocity = 5
            
            # chargemen des tires
            import __main__
            self.image = __main__.laser_img
            
            # on center le lazer sur le vaisceau
            self.rect = self.image.get_rect()
            self.rect.x = player.rect.x + (player.rect.width) // 2 - (self.rect.width // 2) + offset_x
            self.rect.y = player.rect.y
            
            
        def move_laser(self):
           
           # deplacement du lazer
           self.rect.y -= self.velocity
           
           # on detruis le laser s'il sort de l'ecran
           if self.rect.y < 0:
               self.kill()
    
except Exception:
    with open("/storage/emulated/0/1_galaxinz/error.txt","w") as f:
        traceback.print_exc(file=f)