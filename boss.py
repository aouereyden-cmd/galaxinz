import pygame
from boss_laser import BossLaser

class Boss(pygame.sprite.Sprite):
    def __init__(self, largeur_ecran, hauteur_ecran, boss_img):
        super().__init__()
        
        # horloge
        self.dernier_tir = 0
        self.cadence_tir = 1500
        
        # groupe des tirs
        self.all_boss_laser = pygame.sprite.Group() 
        
        # propriété du boss
        self.life_boss = 1000
        self.life_boss_max = 1000
        self.attack = 50
        
        self.image = boss_img
        self.rect = self.image.get_rect()
        
        # position de depart
        self.rect.x = largeur_ecran // 2
        self.rect.y = 50
        
        # Mouvement
        self.velocity = 4
        self.direction = 1
        self.largeur_ecran = largeur_ecran
        
        # créer un groupe de laser 
        self.all_laser_boss = pygame.sprite.Group()
    
    # méthode pour les tirs
    def tirer(self, temps_actuel):
        
        cadence_actuelle = self.cadence_tir
        if self.life_boss < self.life_boss_max / 2:
            cadence_actuelle = self.cadence_tir / 2
            
        if temps_actuel - self.dernier_tir > cadence_actuelle:
            # Il tire depuis son centre
            nouveau_laser = BossLaser(self.rect.centerx, self.rect.bottom)
            self.all_boss_laser.add(nouveau_laser)
            self.dernier_tir = temps_actuel
        
        
    def move_boss(self):
        self.rect.x += self.velocity * self.direction
        
        # Rebondir sur les bords
        if self.rect.x >= self.largeur_ecran:
            self.direction = -1            
        elif self.rect.x <= 0:
            self.direction = 1
            
    def draw_health_bar(self, surface):
        ratio = self.life_boss / self.life_boss_max
        if ratio < 0: ratio = 0
        
        largeur_barre = self.image.get_height()
        hauteur_barre = 25
        pos_x = self.rect.centerx - largeur_barre/2
        pos_y = 20
        
         # Fond sombre
        pygame.draw.rect(surface, (50, 0, 0), (pos_x, pos_y, largeur_barre, hauteur_barre))
        
        # Vie (Rouge vif)
        pygame.draw.rect(surface, (255, 0, 0), (pos_x, pos_y, largeur_barre * ratio, hauteur_barre))
        
        # Bordure blanche
        pygame.draw.rect(surface, (255, 255, 255), (pos_x, pos_y, largeur_barre, hauteur_barre), 2)