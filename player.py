try:
    
    import pygame
    import traceback
    from laser import Laser

    # classe du joueur 
    class Player(pygame.sprite.Sprite):
       
       # définir le constructeur de la classe player 
        def __init__(self, large, hauteur):
            super().__init__()
     
            # les propriétées du joueur
            self.attack = 30
             # vie du joueur
            self.life_player = 100
            self.life_player_max = 100
            
            # niveau de laser
            self.niveau_arme = 1
            self.temps_arme = 0
            self.duree_arme = 8000
            
            # importer l'image de base du joueur
            taille_player = int(large * 0.35)
            base_img = pygame.image.load("img/player.png")
            base_img = pygame.transform.smoothscale(
                base_img, 
                (taille_player, taille_player)
            )            
            # image penchée a gauche
            self.left_img = pygame.transform.rotate(base_img, 15)
            # image penchée a droite
            self.right_img = pygame.transform.rotate(base_img, -15)
            # on garde l'image normal
            self.normal_img = base_img
            # image definit l'image de depart
            self.player_img = self.normal_img
            
            # créer un groupe pour stocker les lazer
            self.all_laser = pygame.sprite.Group()
            
            # redimontionner le joueur
            self.rect = self.player_img.get_rect()
            self.rect.x = large
            self.rect.y = hauteur - self.player_img.get_height() - 100
            
            # On garde en mémoire la position précédente pour savoir si on bouge
            self.pos_precedente = self.rect.x
            
            # gestion des bonus
            self.bouclier_actif = False
            self.temps_bouclier = 0
            self.duree_bouclier = 5000 
            
        def laser_player(self):
            
            # générer les laser
            if self.niveau_arme == 1:
                # Tir normal (au centre)
                self.all_laser.add(Laser(self))
            elif self.niveau_arme == 2:
                # Tir triple (un au centre, un à gauche, un à droite)
                self.all_laser.add(Laser(self))
                self.all_laser.add(Laser(self, offset_x=-20)) # Laser décalé à gauche
                self.all_laser.add(Laser(self, offset_x=20))  # Laser décalé à droite
            
        # methode pour les deplacement de joueur  
        def move_player(self, cible_x):
            if cible_x < 0:
                cible_x = 0
            
            nouvelle_position = cible_x - (self.rect.width // 2)
            
            # securiter pour que le joueur ne sort pas de l'ecran
            largeur_ecran = pygame.display.get_surface().get_width()
            
            if nouvelle_position < 0:
                nouvelle_position = 0
            elif nouvelle_position + self.player_img.get_width() > largeur_ecran:
                nouvelle_position = largeur_ecran - self.player_img.get_width()       
            self.rect.x += (nouvelle_position - self.rect.x) * 0.1
            
            # gestion d'inclinaison
            deplacement = self.rect.x - self.pos_precedente
            if deplacement < -1.5:
                self.player_img = self.left_img
            elif deplacement > 1.5:
                self.player_img = self.right_img
            else:
                self.player_img = self.normal_img
                
            # sauvegarde la position pour la prochaine image
            self.pos_precedente = self.rect.x 
            
        
except Exception:
    with open("/storage/emulated/0/1_galaxinz/error.txt","w") as f:
        traceback.print_exc(file=f)