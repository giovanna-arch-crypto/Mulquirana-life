import pygame
#cores
preto = (0, 0, 0)
branco = (255, 255, 255)


#fonte
fonte = pygame.font.Font(None, 35)


#desenhar tela de derrota
def desenhar_derrota(tela):
    tela.fill(preto)
    texto = fonte.render("Aperte R para reiniciar a fase!", True, branco)
    tela.blit(texto, (150, 200))