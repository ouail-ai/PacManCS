import pygame
from pygame import mixer
mixer.init()

# définition de l'ensemble des sons.
opening_sound = pygame.mixer.Sound('opening_sound.wav')
siren_sound = pygame.mixer.Sound('siren.wav')
candy_sound = pygame.mixer.Sound('chomp.wav')
pacman_die_sound = pygame.mixer.Sound('pacman-die.wav')
pacman_fruit_sound = pygame.mixer.Sound('PacMan_eating_fruit_sound.wav')
background_sound = pygame.mixer.Sound('PacMan_Theme.wav')

# On crée la fonction permettant de jouer du son parrallélement au jeu et qui arrete avec la fermeture de la fenetre
def candy_sound_play():
    candy_sound.play()
    candy_sound.set_volume(0.8)
    candy_sound.fadeout(300)
# Mettre la musique en marche 
def sound_play():
    siren_sound.play(-1)
    siren_sound.set_volume(0.5)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            mixer.music.stop()

# lancer la musique game over si la partie est perdue
def game_over_sound():
    pacman_die_sound.play()
    pacman_die_sound.set_volume(0.8)
    game_over.fadeout(900)*

# afficher la fin de la partie
def show_game_over():
    print('Game Over')
    siren_sound.stop()
    pacman_die_sound.play()
    waiting = True
    while waiting:
        global run
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                waiting = False
        text2 = font.render('Game Over', True, (255, 50, 50))

        window.blit(text2, (150, 240))
        pygame.display.flip()
        sleep(2.5)
        break

# Définir la VICTOIRE
def game_win():
    if detect_yellow() ==[] :  # On doit parcourir toute la grille
        return True
    return False

# Afficher la VICTOIRE
def show_win():
    print('YOU WON !!!')
    siren_sound.stop()
    game_won_sound = pygame.mixer.Sound('game_win.wav')
    game_won_sound.play()
    # pacman_die_sound.play()
    if game_win():
        waiting = True
        while waiting:
            global run
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    waiting = False
            text2 = font.render('YOU WON !!!', True, (0, 255, 0))

            window.blit(text2, (170, 250))
            pygame.display.flip()


