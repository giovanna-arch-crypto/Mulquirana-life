import pygame

#cores
branco = (255, 255, 255)
verde = (0, 255, 0)
preto = (0, 0, 0)

fonte = pygame.font.Font(None, 30)

#desenhar tela de vitória
def desenhar_vitoria(tela, total):
    tela.fill(branco)
    texto = fonte.render("Parabéns! Você derrotou o gerente com os seus argumentos inteligentes!", True, preto)
    pontos = fonte.render(f"A sua pontuação total foi: {total}", True, verde)
    tela.blit(texto, (35, 200))
    tela.blit(pontos, (245, 250))