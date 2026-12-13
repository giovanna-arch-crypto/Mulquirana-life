import csv
import pygame
pygame.init()


#janela
largura = 800
altura = 600
tela = pygame.display.set_mode((largura, altura))
pygame.display.set_caption("Muquirana Life")


#background
import os
print(os.getcwd())
background = pygame.image.load("Mulquirana-life/assets/backgrounds/fundo supermercado.png")
background = pygame.transform.scale(
    background,
    (800, 600)
)
#menu
from src.menu import desenhar_menu, controle_menu, selec_opcao
preto = (0, 0, 0)

#personagem
from src.player import Player, move, draw, animar


estado = "menu"
rodando = True
relogio = pygame.time.Clock()


#derrota
from src.derrota import desenhar_derrota

#vitória
from src.vitória import desenhar_vitoria

#cupons
from src.pontos import criar_cupom, movimento, draw_cupom, soma
grupo_cupons = []
for i in range(4):
    cupom = criar_cupom()
    grupo_cupons.append(cupom) #vai criar um grupo que vai armazenar os 4 cupons

#pausa
from src.pausa import desenhar_pausa, controle_pausa, selec_opcaopausa
#pontuação
total = 0
fonte = pygame.font.Font(None, 36) #pra mostrar a pontuação na tela

#boss
import src.boss as boss

#jogo
while rodando:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            rodando = False
        if estado == "menu":
            controle_menu(evento)
            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_RETURN:
                    resultado = selec_opcao()
                    if resultado == "jogar":
                        with open("checkpoint.csv", "r") as arq:
                            if "boss" in arq.read():
                                estado = "boss"
                            else:
                                estado = "jogo"
                    elif resultado == "sair":
                        rodando = False
        elif estado == "derrota":
            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_r:       
                    with open("checkpoint.csv", "r") as arq:
                        if "boss" in arq.read():
                            boss.vidas[0] = 3
                            boss.vidas[1] = 3
                            boss.partida = 1
                            boss.part = 0
                            boss.rolados = False
                            estado = "boss"
                        else:
                            total = 0
                            grupo_cupons.clear()
                            for i in range(4):
                                cupom = criar_cupom()
                                grupo_cupons.append(cupom)
                            estado = "jogo"
        elif estado == "boss":
            with open("checkpoint.csv", "w") as arq:
                arq.write("boss")
            estado = "boss"
            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_RETURN and not boss.rolagem:
                    boss.rolagem = True
                    boss.Sistema_Boss_Fight()
        #menu de pausa
        elif estado == "jogo":
            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_ESCAPE:
                    estado = "pausado"        
    # MENU DE PAUSA
        elif estado == "pausado":
            controle_pausa(evento)
            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_ESCAPE:
                    estado = "jogo"
                elif evento.key == pygame.K_RETURN:
                    resultado = selec_opcaopausa()
                    if resultado == "continuar":
                        estado = "jogo"
                    elif resultado == "menu":
                        estado = "menu"
                    elif resultado == "sair":
                        rodando = False
                    elif resultado == "reiniciar":
                        with open("checkpoint.csv", "w") as arq:
                            arq.write("")
                        estado = "derrota"
    #desenho do menu
    if estado == "menu":
        desenhar_menu(tela)
    elif estado == "jogo":
        tela.blit(background, (0,0))
        dt = relogio.tick (60)/ 1000.0
        move(Player)
        animar(Player, dt)
        texto = fonte.render(f"Pontuação: {total}", True, (255, 255, 255))
        tela.blit(texto, (10, 10))
        for i, cupom in enumerate(grupo_cupons):
            movimento(cupom, dt)
            draw_cupom(cupom, cupom["funcao"],tela)
            if Player["rect"].colliderect(cupom["rect"]):  
                total = soma(cupom["funcao"],total)
                grupo_cupons[i] = criar_cupom()
            if total >= 500:
                estado = "boss"
            if total < 0:
                with open("checkpoint.csv", "w") as arq:
                    arq.write("")
                estado = "derrota"
        draw(Player, tela)
    elif estado == "derrota":
        desenhar_derrota(tela)
    elif estado == "boss":
        boss.desenhar_boss(tela)
        if boss.vidas[0] == 0:
            estado = "derrota"
        if boss.vidas[1] == 0:
            with open ("checkpoint.csv", "w") as arq:
                arq.write ("")
            estado = "vitória"
    elif estado == "pausado":
        desenhar_pausa(tela)
    elif estado == "vitória":
        desenhar_vitoria(tela, total)
    pygame.display.flip()


   


pygame.quit
