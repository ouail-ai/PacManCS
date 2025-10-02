import pygame
from pygame import mixer
mixer.init()

# définition de l'ensemble des sons.
opening_sound = pygame.mixer.Sound('sounds/opening_sound.wav')
siren_sound = pygame.mixer.Sound('sounds/siren.wav')
candy_sound = pygame.mixer.Sound('sounds/chomp.wav')
pacman_die_sound = pygame.mixer.Sound('sounds/pacman-die.wav')
pacman_fruit_sound = pygame.mixer.Sound('sounds/PacMan_eating_fruit_sound.wav')
background_sound = pygame.mixer.Sound('sounds/PacMan_Theme.wav')

# On crée la fonction permettant de jouer du son parrallélement au jeu et qui arrete avec la fermeture de la fenetre
def candy_sound_play():
    candy_sound.play()
    candy_sound.set_volume(0.8)
    candy_sound.fadeout(100)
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
    pacman_die_sound.fadeout(900)

def opening_music_play():
    opening_sound.play()
    opening_sound.set_volume(0.8)
    opening_sound.fadeout(5000)
    
def background_sound_play():
    opening_sound.play()
    opening_sound.set_volume(0.8)
    
def pacman_die_sound_play():
    pacman_die_sound.play()
    pacman_die_sound.set_volume(0.8)
    pacman_die_sound.fadeout(1000)
    
def pacman_fruit_sound_play():
    pacman_fruit_sound.play()
    pacman_fruit_sound.set_volume(0.8)
    pacman_fruit_sound.fadeout(1000)
    
def siren_sound_play():
    siren_sound.play()
    siren_sound.set_volume(0.8)
    siren_sound.fadeout(8000)