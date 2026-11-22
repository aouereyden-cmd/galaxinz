
try:
    import pygame
    import traceback
    import random
    from player import Player
    from ennemy import Ennemy
    from explosion import Explosion
    from bonus import Bonus
    from boss import Boss
    from particule import Debris
    from meteorite import Meteorite
    import __main__
    
    
    # class principale du jeu
    
    class Game:
        def __init__(self, large, hauteur):
            
            # etat du jeu
            self.large = large
            self.hauteur = hauteur
            
            self.playing = False
            self.boss_est_mort = False

            # animation de meteorite
            self.all_meteorites = pygame.sprite.Group()
            self.dernier_meteorite = 0
            self.cadence_meteorite = 1000 # Une météorite toutes les 1 seconde (ajuste selon la difficulté)
            
             # Système de vagues
            self.vague = 1
            self.ennemis_restants = 5 # Nombre d'ennemis à tuer pour passer la vague
            self.ennemis_tues = 0
            
            # génerer notre joueur
            self.player = Player(self.large, self.hauteur)
            
            # génerer notre joueur
            self.all_boss = pygame.sprite.Group()
            self.temps_debut_party = pygame.time.get_ticks()
            self.boss_apparu = False
            
            # groupe des ennemies
            self.all_ennemy = pygame.sprite.Group()
            
            # groupe les explosions
            self.all_explosion = pygame.sprite.Group()
            self.all_debris = pygame.sprite.Group()
            
            # groupe des bonus
            self.all_bonus = pygame.sprite.Group()
        
        def game_update(self, screen):
            
            # apparition du boss
            temps_actuel = pygame.time.get_ticks()
            
            temps_ecoule = temps_actuel - self.temps_debut_party
            
            if temps_ecoule > 20000 and not self.boss_apparu:
                nouveau_boss = Boss(__main__.largeur, self.hauteur, __main__.boss_img)
                self.all_boss.add(nouveau_boss)
                self.boss_apparu = True
                self.all_ennemy.empty()
                
           # Apparition des météorites
            if temps_actuel - self.dernier_meteorite > self.cadence_meteorite:
                nouvelle_meteorite = Meteorite(__main__.largeur, __main__.meteorites_img)
                self.all_meteorites.add(nouvelle_meteorite)
                self.dernier_meteorite = temps_actuel 
            
            # gestion des tirs automatique
            temps_actuel = pygame.time.get_ticks()
            if temps_actuel - __main__.dernier_spawn > __main__.cadence_tirs:
                self.player.laser_player() # on tir
                __main__.dernier_spawn = temps_actuel
                
            # gestion des ennemy actifs
            if self.ennemis_tues < self.ennemis_restants:
                if temps_actuel - __main__.dernier_ennemy > __main__.cadence_ennemy and len(self.all_ennemy) < 3:
                    self.spawn_ennemy() 
                    __main__.dernier_ennemy = temps_actuel
            else:
                self.vague += 1
                self.ennemis_restants += 3
                self.ennemis_tues = 0
                
            # apparition des bonus
            if temps_actuel - __main__.dernier_bonus > __main__.cadence_bonus:
                pos_x = random.randint(50, __main__.largeur - 50)
                if random.random() > 0.5:
                    nouveau_bonus = Bonus(pos_x, -50, __main__.bonus_bouclier, "bouclier")
                else:
                    nouveau_bonus = Bonus(pos_x, -50, __main__.bonus_life, "vie")
                self.all_bonus.add(nouveau_bonus)
                __main__.dernier_bonus = temps_actuel
            
            # Appliquer les projectile du joueur   
            self.player.all_laser.draw(screen)
            for laser in self.player.all_laser:
                laser.move_laser()
            
            # Appliquer les ennemys
            self.all_ennemy.draw(screen)
            for ennemy in self.all_ennemy:
                ennemy.move_ennemy() 
            
            # chargement du joueur
            screen.blit(self.player.player_img, self.player.player_img.get_rect(center=self.player.rect.center))
            
            # gestion des collision laser/ennemies
            for laser in self.player.all_laser:
                ennemys_touches = pygame.sprite.spritecollide(laser, self.all_ennemy, False)
                if ennemys_touches:
                    laser.kill()
                    for ennemy in ennemys_touches:
                        ennemy.life_ennemy -= self.player.attack
                    
                        if ennemy.life_ennemy <= 0:
                            __main__.score += 10
                            ennemy.kill()
                            self.ennemis_tues += 1
                            # On crée 10 débris
                            for _ in range(10):
                                debris = Debris(ennemy.rect.centerx, ennemy.rect.centery)
                                self.all_debris.add(debris)
                            __main__.secousse = 5
                            explosion = Explosion(ennemy.rect.centerx, ennemy.rect.centery, __main__.explosions_img)
                            self.all_explosion.add(explosion)
            
            # Affichage de la vague
            police = pygame.font.Font("Game.ttf", 40)
            texte_vague = police.render(f"Vague: {self.vague}", True, (255, 255, 255))
            screen.blit(texte_vague, (20, 60)) # Juste en dessous de la barre de vie
                        
            # dessine lles barre de vie des ennemies
            for ennemy in self.all_ennemy:
                ennemy.life_ennemy_bar(screen)
            
            # collision ennemies/joueur
            ennemy_qui_touche = pygame.sprite.spritecollide(self.player, self.all_ennemy, True)
            if ennemy_qui_touche:
                if not self.player.bouclier_actif:
                    for ennemy in ennemy_qui_touche:
                        self.player.life_player -= ennemy.attack
                        if self.player.life_player <= 0:
                            explosion = Explosion(ennemy.rect.centerx, ennemy.rect.centery, __main__.explosions_img)
                            self.all_explosion.add(explosion)
                            self.game_over()
                
            # gestion de la vie du jouer
            pourcentage_vie = self.player.life_player / self.player.life_player_max
            
                # dimension de la barre
            largeur_barre = 250
            hauteur_barre = 30
            pos_x = 20
            pos_y =  20
            
            # barre de fond
            pygame.draw.rect(screen, (100, 0, 0), (pos_x, pos_y, largeur_barre, hauteur_barre))
            
            # vie restante du jouer
            largeur_verte = int(largeur_barre * pourcentage_vie)
            pygame.draw.rect(screen, (0, 200, 0), (pos_x, pos_y, largeur_verte, hauteur_barre))
            
            # Bordure noire 
            pygame.draw.rect(screen, (0, 0, 0), (pos_x, pos_y, largeur_barre, hauteur_barre), 2)
            
            # Mise à jour et affichage des explosions
            self.all_explosion.update()
            self.all_explosion.draw(screen)
            
            # particule
            self.all_debris.update()
            self.all_debris.draw(screen)
            
            # Mouvement et affichage du boss
            for boss in self.all_boss:
                boss.move_boss()
                boss.tirer(temps_actuel)
                boss.draw_health_bar(screen)            
               
               # On déplace et affiche ses lasers
                for laser in boss.all_boss_laser:
                   laser.move(self.hauteur)
                boss.all_boss_laser.draw(screen)
                                
               
                if pygame.sprite.spritecollide(self.player, boss.all_boss_laser, True):
                   self.player.life_player -= 15 # Le laser fait 15 dégâts
                   if self.player.life_player <= 0:
                       self.game_over()
            
            self.all_boss.draw(screen)
            
            # collision laser/boss
            for laser in self.player.all_laser:
                boss_touches = pygame.sprite.spritecollide(laser, self.all_boss, False)
                if boss_touches:
                    
                    laser.kill()
                    for boss in boss_touches:
                        boss.life_boss -= self.player.attack
                        if boss.life_boss <= 0:                  
                            __main__.score += 20
                            boss.kill()
                            self.boss_est_mort = True
                            __main__.secousse = 20
                           
                            for _ in range(5):
                               exp = Explosion(boss.rect.centerx + random.randint(-50, 50), boss.rect.centery + random.randint(-50, 50), __main__.explosions_img)
                               self.all_explosion.add(exp)
            
            
            # Collision Joueur / Boss
            if pygame.sprite.spritecollide(self.player, self.all_boss, False):
                self.player.life_player -= 50
                if self.player.life_player <= 0:
                   self.game_over()  
            
            # Mouvement et affichage des bonus
            for bonus in self.all_bonus:
                bonus.move_bonus(self.hauteur)
            self.all_bonus.draw(screen)
            
            # collision joueur/bonus
            bonus_touches = pygame.sprite.spritecollide(self.player, self.all_bonus, True)
            if bonus_touches:
                for bonus in bonus_touches:
                    if bonus.type == "vie":
                        self.player.life_player += 10
                        if self.player.life_player > self.player.life_player_max:
                            self.player.life_player = self.player.life_player_max
                    elif bonus.type == "bouclier":
                        self.player.bouclier_actif = True
                        self.player.temps_bouclier = pygame.time.get_ticks()
                    elif bonus.type == "arme":
                        self.player.niveau_arme = 2
                        self.player.temps_arme = pygame.time.get_ticks()
                        
            # Mouvement et affichage des météorites
            for meteorite in self.all_meteorites:
                meteorite.move(self.hauteur)
            self.all_meteorites.draw(screen)
   
            # Collision Météorite / Joueur
            meteorites_touchees = pygame.sprite.spritecollide(self.player, self.all_meteorites, False)
            if meteorites_touchees:
                for met in meteorites_touchees:
                    met.kill() # On détruit la météorite
            # On crée une explosion à sa position
                    exp = Explosion(met.rect.centerx, met.rect.centery, __main__.explosions_img)
                    self.all_explosion.add(exp)
            
                    self.player.life_player -= 15
                    if self.player.life_player <= 0:
                        self.game_over()
        
        def game_over(self):
            """Remet le jeu à neuf"""
            
            # on vide tout les groupe
            self.all_ennemy.empty()
            self.all_explosion.empty()
            self.all_bonus.empty()
            self.player.all_laser.empty()
            self.all_boss.empty()
            self.boss_apparu = False
            self.temps_debut_party = pygame.time.get_ticks()
            self.all_meteorites.empty()
            __main__.dernier_meteorite = pygame.time.get_ticks()
            
            # on reinitialise la vie du joueur
            self.player.life_player = self.player.life_player_max
            self.playing = False
            
            # etat
            __main__.etat = "game_over" 
            
            # On remet le joueur au centre en bas
            self.player.rect.x = self.large
            self.player.pos_precedente = self.player.rect.x
            
            # On remet les chronos à zéro pour éviter le "bug de la pluie d'ennemis"
            __main__.dernier_spawn = pygame.time.get_ticks()
            __main__.dernier_ennemy = pygame.time.get_ticks()
            __main__.dernier_bonus = pygame.time.get_ticks()
            
        def spawn_ennemy(self):
            ennemy = Ennemy(self.large, self.hauteur, __main__.ennemys_img)
            
            if not pygame.sprite.spritecollide(ennemy, self.all_ennemy, False):
                self.all_ennemy.add(ennemy)
                
            else:
                pass
       
except Exception:
    with open("/storage/emulated/0/1_galaxinz/error_game.txt","w") as f:
        traceback.print_exc(file=f)  