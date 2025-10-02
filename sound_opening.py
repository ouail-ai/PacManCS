import pygame
import sys

pygame.init()
son_bouton = pygame.mixer.Sound('sounds/bouton.mp3')
#son_bouton = pygame.mixer.Sound('sounds/spf.mp3')
longueur = 620
largeur = 580

blanc = (255, 255, 255)
noir = (0, 0, 0)
gris = (50, 50, 50)

fenetre = pygame.display.set_mode((longueur, largeur))
pygame.display.set_caption('Pacman')

font = pygame.font.Font('fonts/game_over.ttf', 60)

def draw_text(text, font, color, surface, x, y):
    text_obj = font.render(text, True, color)
    text_rect = text_obj.get_rect()
    text_rect.center = (x, y)
    surface.blit(text_obj, text_rect)

def main():
    running = True
    show_menu = True
    choice_level = False
    start_button = pygame.Rect(longueur // 4, largeur // 2, longueur // 2, 50)
    map_buttons = [pygame.Rect(longueur // 4, largeur // 3, longueur // 2, 50),
              pygame.Rect(longueur // 4, largeur // 2, longueur // 2, 50)]
    map_text = ["Carte par défault","Carte aléatoire"]
    levels = [pygame.Rect(longueur // 4, largeur // 3, longueur // 2, 50),
              pygame.Rect(longueur // 4, largeur // 2, longueur // 2, 50),
              pygame.Rect(longueur // 4, largeur * 2 // 3, longueur // 2, 50)]
    levels_text = ['Niveau 1', 'Niveau 2', 'Niveau 3']
    selected_level = "None"
    selected_mode = "None"

    while running:
        fenetre.fill(noir if show_menu else blanc)
        fenetre.blit(background_image, (0, 0))

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.MOUSEBUTTONDOWN:
                mouse_pos = event.pos
                if show_menu:
                    if start_button.collidepoint(mouse_pos):
                        show_menu = False
                        son_bouton.play()
                elif choice_level:
                    for i, map_button in enumerate(map_buttons):
                        if map_button.collidepoint(mouse_pos):
                            selected_mode = map_text[i]
                            son_bouton.play()
                            choice_level = False
                else:
                    for i, level in enumerate(levels):
                        if level.collidepoint(mouse_pos):
                            selected_level = levels_text[i]
                            son_bouton.play()
                            return (selected_mode,selected_level)

        if show_menu:
            draw_text('PACMAN', font, blanc, fenetre, longueur // 2, largeur // 4)
            pygame.draw.rect(fenetre, gris, start_button)
            draw_text('Start', font, blanc, fenetre, start_button.centerx, start_button.centery)
            choice_level = True
        elif choice_level :
            draw_text('Choisir une carte', font, blanc, fenetre, longueur // 2, largeur // 4)
            for i, map_button in enumerate(map_buttons):
                pygame.draw.rect(fenetre, gris, map_button)
                draw_text(map_text[i], font, blanc, fenetre, map_button.centerx, map_button.centery)
        else:
            draw_text('Choisissez un niveau', font, blanc, fenetre, longueur // 2, largeur // 4 - 50)
            for i, level in enumerate(levels):
                pygame.draw.rect(fenetre, gris, level)
                draw_text(levels_text[i], font, blanc, fenetre, level.centerx, level.centery)

        pygame.display.flip()

    pygame.quit()
    sys.exit()

background_image = pygame.image.load('graphics/pacman.jpg')
background_image = pygame.transform.scale(background_image, (longueur, largeur))

pygame.mixer.music.load('sounds/music_pacman.mp3')
#pygame.mixer.music.load('sounds/spf.mp3')
pygame.mixer.music.play((-1))

if __name__ == '__main__':
    main()
