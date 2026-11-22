try:
    
    import pygame
    import traceback
    import random
    from game import Game
    from particule import Particule
    
    
    def flouter_surface(surface, facteur=0.1):
        """Prend une surface, la réduit puis l'agrandit pour créer un effet de flou."""
        largeur, hauteur = surface.get_size()
        # On calcule la petite taille (ex: 10% de la taille originale)
        petite_taille = (int(largeur * facteur), int(hauteur * facteur))
    
        # On réduit l'image (ça mélange les pixels)
        petite_image = pygame.transform.smoothscale(surface, petite_taille)
    
        # On la remet à la taille originale (ça lisse le résultat)
        image_floue = pygame.transform.smoothscale(petite_image, (largeur, hauteur))
        return image_floue      
    
    def charger_highscore():
        try:
            with open("highscore.txt", "r") as f:
                return int(f.read())
        except:
            return 0 # Si le fichier n'existe pas, le score est de 0

    def sauvegarder_highscore(score):
        ancien_score = charger_highscore()
        if score > ancien_score:
            with open("highscore.txt", "w") as f:
                f.write(str(score))
        
    
    pygame.init()
    pygame.mixer.init()
    etat = "acceuil"
            
            
    # dimention de la fenêtre du jeu
    
    screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
    pygame.display.set_caption("Galaxinz")
    largeur, hauteur = screen.get_size()
    large, haut = largeur//2, hauteur//2
    horloge = pygame.time.Clock()
    
    # création du voile noire pour les transitions
    voile_noire = pygame.Surface((largeur, hauteur))
    voile_noire.fill((0, 0, 0))

    # chargement du fond d'ecran de jeu
    bg = pygame.image.load("img/fond.jpg").convert()
    
    # Variable pour le tutoriel
    temps_debut_jeu = 0 
    afficher_tutoriel = False  
    
    # chargemen des tires
    laser_img = pygame.image.load("img/tirs.png").convert_alpha()            
    laser_img = pygame.transform.smoothscale(
        laser_img,
        (20, 60)
    )
    
    #  chargement des ennemies
    ennemys_img = [ 
                pygame.image.load("img/a1.png"),
                pygame.image.load("img/a2.png"),
                pygame.image.load("img/a3.png"),
                pygame.image.load("img/a4.png"),
                pygame.image.load("img/a5.png")
    ]
    # on redimentionne les ennemies
    ennemy_width = int(large * 0.35)            
    ennemy_redim = [] 
    for img in ennemys_img:
        factor_redim = ennemy_width / img.get_width()
        ennemy_height = int(img.get_height() * factor_redim)
        ennemy_img = pygame.transform.smoothscale(
            img, 
            (ennemy_width, ennemy_height)
        )
        ennemy_redim.append(ennemy_img)
    ennemys_img = ennemy_redim
    
    # chargement et decoupage de l'image explosion automatiquement   
    explosions_img = []    
    for i in range(1, 7):
        img = pygame.image.load(f"img/explosion{i}.png").convert_alpha()
        # On les redimensionne (par exemple 120x120 pixels)
        img = pygame.transform.smoothscale(img, (120, 120))
        explosions_img.append(img)
        
    # Chargement des images de météorites
    meteorites_img = []
    for i in range(1, 6): # De 1 à 5
        img = pygame.image.load(f"img/meteor{i}.png").convert_alpha()
        # On les redimensionne (par exemple 80x80 pixels)
        img = pygame.transform.smoothscale(img, (80, 80))
        meteorites_img.append(img)        
    
    # redimensioner les boutons
    def redim(img, new_largeur):
        reduction_pourcentage = new_largeur / img.get_width()
        new_hauteur = int(img.get_height() * reduction_pourcentage)
        img_redim = pygame.transform.smoothscale(
        img,
        (new_largeur ,new_hauteur)
       )
        return img_redim
    
    # chargement des elements de l'ecran d'accueil
    title = pygame.image.load("img/title.png").convert_alpha()
    title = redim(title, 700)    
    title_rect = title.get_rect(
               center=(large,
               haut - 200)
              ) 
    
    # chargement du bouton joueur
    playing_button = pygame.image.load("img/jouer_pixelart.png").convert_alpha()
    playing_button = redim(playing_button, 250)
    playing_button_rect = playing_button.get_rect(
        center=(large,
        haut + 10)
    )
    
    # chargement du bouton quitter
    quit_button = pygame.image.load("img/quiter.png").convert_alpha()
    quit_button = redim(quit_button, 250)
    quitter_rect = quit_button.get_rect(
               center=(large,
               haut + playing_button.get_height()) 
              ) 
    # classe principale du jeu
    game = Game(large, hauteur)
    
    # chargement des bonus
    bonus_life = pygame.image.load("img/bonus_vie.png")
    bonus_life = pygame.transform.smoothscale(
        bonus_life,
        (50, 50)
    )
    bonus_bouclier = pygame.image.load("img/bonus_bouclier.png")
    bonus_bouclier = pygame.transform.smoothscale(
        bonus_bouclier,
        (50, 50)
    )
    
    # Chargement de l'image du boss
    boss_img = pygame.image.load("img/boss.png").convert_alpha()
    # On le redimensionne pour qu'il soit imposant (ex: 250x250)
    boss_img = redim(boss_img, 250)
    
    # variable pour géré le temps de recharge des tirs
    dernier_spawn = 0
    cadence_tirs = 500
    dernier_ennemy = 0
    cadence_ennemy = 600 
    
    # varriable pour gérer le temps de recharge du bonus de vie
    dernier_bonus = 0
    cadence_bonus = 25000
    
    # varriable pour gérer les transitions
    etat = "menu"
    alpha = 0
    transition_en_cours = False
    prochain_etat = ""
    sens_transition = -1
    ecran_gele = None
    
    # score
    score = 0
    police = pygame.font.Font("Game.ttf", 40)
    highscore = charger_highscore() 
    
    # Variables pour le screen shake
    secousse = 0
    secousse_max = 15
    
    # Variables pour le fond défilant
    fond_y1 = 0
    fond_y2 = -hauteur # Le deuxième fond commence juste au-dessus de l'écran
    vitesse_fond = 2
    
    # Boutons du menu
    btn_jouer = pygame.image.load("img/jouer_pixelart.png").convert_alpha()
    btn_quitter = pygame.image.load("img/quiter.png").convert_alpha()
    btn_parametres = pygame.image.load("img/btn_parametres.png").convert_alpha()
    btn_scores = pygame.image.load("img/btn_scores.png").convert_alpha()
    btn_rejouer = pygame.image.load("img/btn_rejouer.png").convert_alpha()
    btn_reprendre = pygame.image.load("img/btn_reprendre.png").convert_alpha()
    btn_pause = pygame.image.load("img/btn_pause.png").convert_alpha()
    img_game_over = pygame.image.load("img/game_over.png").convert_alpha()

    # On redimensionne tous les boutons (utilise ta fonction redim())
    # Exemple :
    btn_jouer = redim(btn_jouer, 250)
    btn_quitter = redim(btn_quitter, 250)
    btn_pause = redim(btn_pause, 50)
    img_game_over =  redim(img_game_over, 700)
    # ... fais pareil pour les autres ...
    
    # Créer les rectangles pour détecter les clics (à placer dans le menu)
    rect_jouer = btn_jouer.get_rect(center=(large, haut - 50))
    rect_scores = btn_scores.get_rect(center=(large, haut + 50))
    rect_parametres = btn_parametres.get_rect(center=(large, haut + 150))
    rect_quitter = btn_quitter.get_rect(center=(large, haut + 250))
    
   
    son_actif = True # Variable globale pour savoir si le son est activé
    
    # Chargement de la  musique
    pygame.mixer.music.load("sound/mf.mp3")
    # music de fond
    pygame.mixer.music.play(-1) 
     
    # boucle principale du jeu
    particules = pygame.sprite.Group()
    run = True
    while run:        
         
        # On calcule un décalage aléatoire si on doit trembler
        offset_x = 0
        offset_y = 0
        if secousse > 0:
            offset_x = random.randint(-secousse, secousse)
            offset_y = random.randint(-secousse, secousse)
            secousse -= 1 # On réduit la secousse petit à petit
       
        # On dessine le fond avec le décalage
        # --- DÉFILEMENT DU FOND (PARALLAXE) ---
        fond_y1 += vitesse_fond
        fond_y2 += vitesse_fond
        
        # Si le premier fond sort de l'écran, on le replace en haut
        if fond_y1 >= hauteur:
            fond_y1 = -hauteur
        # Si le deuxième fond sort de l'écran, on le replace en haut
        if fond_y2 >= hauteur:
            fond_y2 = -hauteur
            
        # On dessine les deux fonds (avec le décalage du screen shake si besoin)
        screen.blit(bg, (offset_x, fond_y1 + offset_y))
        screen.blit(bg, (offset_x, fond_y2 + offset_y))
        
        if random.randint(1, 10) == 1:
            particules.add(Particule(largeur, hauteur))
        
        for p in particules:
            p.move(hauteur)
        particules.draw(screen)
        
        
        
        # gestionnaire des évènements
        for event in pygame.event.get():
            # verfier si on quitte le jeu            
            if event.type == pygame.QUIT:
                run = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    run = False
                    
            # activer le jeu après avoir presser le bouton game
            elif event.type == pygame.MOUSEBUTTONDOWN and not transition_en_cours:
                if etat == "menu":
                    if playing_button_rect.collidepoint(event.pos):
                        transition_en_cours = True
                        prochain_etat = "jeu"
                        sens_transition = 1
                        game.game_over()
                        game.playing = True
                        # Activer le tutoriel
                        afficher_tutoriel = True
                        temps_debut_jeu = pygame.time.get_ticks()
                    
                    if quitter_rect.collidepoint(event.pos):
                        run = False
            
            # Si on clique sur pause
            rect_pause = btn_pause.get_rect(topright=(largeur - 20, 20))
            if event.type == pygame.MOUSEBUTTONDOWN:
                if rect_pause.collidepoint(event.pos):
                    capture = screen.copy() 
                   # On applique le flou (facteur 0.05 = très flou, 0.2 = léger)
                    ecran_gele = flouter_surface(capture, 0.05) 
                    etat = "pause"
                                
            elif etat == "pause":
                # 1. On affiche la photo de l'écran floutée
                if ecran_gele:
                    screen.blit(ecran_gele, (0, 0))
                else:
                    screen.fill((0, 0, 0)) # Sécurité si la photo n'existe pas

                # 2. On ajoute un voile semi-transparent     noir par-dessus
                voile_pause = pygame.Surface((largeur, hauteur))
                voile_pause.set_alpha(100) # 100 sur 255 pour assombrir sans cacher
                voile_pause.fill((0, 0, 0))
                screen.blit(voile_pause, (0, 0))
            
                # 3. On affiche le titre "PAUSE" et le bouton "Reprendre"
                police_titre = pygame.font.Font("Game.ttf", 80) # Utilise ta police
                texte_pause = police_titre.render("PAUSE", True, (255, 255, 255))
                screen.blit(texte_pause, (largeur//2 - texte_pause.get_width()//2, haut - 150))
            
                # Bouton Reprendre (centré)
                rect_reprendre = btn_reprendre.get_rect(center=(large, haut + 50))
                screen.blit(btn_reprendre, rect_reprendre)
            
                # Bouton Menu (optionnel, pour quitter la partie)
                rect_menu_pause = btn_quitter.get_rect(center=(large, haut + 150))
                screen.blit(btn_quitter, rect_menu_pause)
            
                # 4. Gestion des clics sur les boutons de pause
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if rect_reprendre.collidepoint(event.pos):
                        etat = "jeu" # On reprend le jeu
                        ecran_gele = None # On efface la photo pour libérer la mémoire
                    
                    if rect_menu_pause.collidepoint(event.pos):
                        etat = "menu" # On retourne au menu principal
                        game.game_over() # On réinitialise le jeu
                        ecran_gele = None
                    
 
            
                           
            elif etat == "game_over":
                # Afficher l'image Game Over
                screen.blit(img_game_over, (largeur//2 - img_game_over.get_width()//2, haut - 400))
            
                # Afficher le score final
                texte_score_final = police.render(f"Score: {score}", True, (255, 255, 255))
                screen.blit(texte_score_final, (largeur//2 - texte_score_final.get_width()//2, haut - 50))
            
                # Bouton Rejouer
                rect_rejouer = btn_rejouer.get_rect(center=(large, haut + 50))
                screen.blit(btn_rejouer, rect_rejouer)
            
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if rect_rejouer.collidepoint(event.pos):
                        # On relance le jeu
                        game.game_over() # On nettoie tout
                        etat = "jeu"           
      
                    
            
                               
         # deplacement du joueur
        if etat == "jeu" and not transition_en_cours:
            if pygame.mouse.get_pressed()[0]:
                doigt_x = pygame.mouse.get_pos()[0]
                game.player.move_player(doigt_x)
             
           
        # logique de transition
        if transition_en_cours:
            alpha += 15 * sens_transition
            
            # si l'ecran est totalement noir
            if alpha >= 255:
                alpha = 255
                sens_transition = -1
                etat = prochain_etat
                
                if etat == "jeu":
                    game.playing = True
                    
                    
            elif alpha <= 0:
                alpha = 0
                transition_en_cours = False
                
        # on dessine le menu
        if etat == "menu":
            screen.blit(title, title_rect)
            screen.blit(playing_button, playing_button_rect)
            screen.blit(quit_button,  quitter_rect)
            
            # Affichage du meilleur score
            police_menu = pygame.font.Font("Game.ttf", 40)
            texte_highscore = police_menu.render(f"Meilleur score: {highscore}", True, (255, 215, 0)) # En jaune/or
            screen.blit(texte_highscore, (largeur//2 - texte_highscore.get_width()//2, hauteur - 100))
                 
        # verifi si le jeu est encours d'excution
        elif etat == "jeu":
            if game.playing:
                game.game_update(screen)
                sauvegarder_highscore(score)
                highscore = charger_highscore()
                # ESTION DU TUTORIEL 
                if afficher_tutoriel:
                    temps_actuel = pygame.time.get_ticks()
                    if temps_actuel - temps_debut_jeu > 3000: # 3000 ms = 3 secondes
                        afficher_tutoriel = False
                    else:
                        # Afficher le texte
                        police_tuto = pygame.font.Font("Game.ttf", 50) # Une belle police
                        texte_tuto = police_tuto.render("Glissez votre doigt pour bouger !", True, (255, 255, 0))
                        # Le centrer à l'écran
                        pos_x = largeur // 2 - texte_tuto.get_width() // 2
                        pos_y = hauteur // 2
                        screen.blit(texte_tuto, (pos_x, pos_y))
            else:
                if not transition_en_cours:
                    transition_en_cours = True
                    prochain_etat = "menu"
                    sens_transition = 1
                    game.playing = False
                    sauvegarder_highscore(score)
                    highscore = charger_highscore() 
        
        
        # dessin du voile noir
        if alpha > 0:
            voile_noire.set_alpha(alpha)
            screen.blit(voile_noire, (0, 0))
        
        # --- AFFICHAGE DES FPS (Debug) ---
        # On ne l'affiche que si le jeu est en cours
        if etat == "jeu":
            police_debug = pygame.font.Font("Game.ttf", 20)
            # get_fps() renvoie une valeur à virgule, on l'arrondit
            fps_actuel = int(horloge.get_fps())
            texte_fps = police_debug.render(f"FPS: {fps_actuel}", True, (0, 255, 0))
            screen.blit(texte_fps, (largeur - 100, 10))
            # Afficher le bouton pause
            rect_pause = btn_pause.get_rect(topright=(largeur - 20, 20))
            screen.blit(btn_pause, rect_pause)
            

        
        # L'afficher le score
        texte_score = police.render(f"Score: {score}", True, (255, 255, 255))
        screen.blit(texte_score, (largeur - 250, 20))
        
        # mise à jour de l'ecran
        pygame.display.flip()
        horloge.tick(60)        
        
    
except Exception:
    with open("/storage/emulated/0/1_galaxinz/error.txt","w") as f:
        traceback.print_exc(file=f)

finally:
   pygame.quit()  
