import pygame
import random

style_cupom = pygame.image.load("Mulquirana-life/assets/backgrounds/cupons_positivos_negativos.png").convert_alpha()

LARG_frame = style_cupom.get_width() // 3
ALT_frame = style_cupom.get_height() // 2

def carregar_cupons(linha, quantd):
    frames = []
    for coluna in range (quantd):
        x = coluna * LARG_frame
        y = linha * ALT_frame
        frame = style_cupom.subsurface((x, y, LARG_frame, ALT_frame))
        frame = pygame.transform.scale(frame,(90, 100))
        frames.append(frame)
    return frames

cupons_amarelos = carregar_cupons(0, 3)
cupons_vermelhos = carregar_cupons (1, 2)

def img_igual(funcao):
    if funcao == 10:
        return cupons_amarelos[0]
    elif funcao == 25:
        return cupons_amarelos[1]
    elif funcao == 50:
        return cupons_amarelos[2]
    elif funcao == -10:
        return cupons_vermelhos[0]
    elif funcao == -25:
        return cupons_vermelhos[1]

def criar_cupom():
    cupom = {
        #posições
        "funcao": random.choice([10,25,50,-10,-25]), #pra escolher uma função aleatória dentro do vetor
        "img_func": img_igual("funcao"),
        "x": random.randint(0, 450), #pra aparecer em cantos aleatórios
        "y": random.randint(-700, -50),
        #dimensões
        "largura": 90,
        "altura": 100,
        #velocidade inicial
        "vy": 180.0,
        #gravidade
        "gravidade": 400.0,
    }
    #define a imgem com base no valor de cima
    cupom["img_func"] = img_igual(cupom["funcao"])

    cupom["rect"] = pygame.Rect (
        cupom["x"],
        cupom["y"],
        cupom["largura"],
        cupom["altura"],
    )
    return cupom
def movimento(cupom, dt):
        cupom["vy"] += cupom["gravidade"] * dt #aumenta a velocidade de acordo com a gravidade
        cupom["y"] += cupom["vy"] * dt #aplica a velocidade na posição do y
        cupom["rect"].y = cupom["y"] #atualiza o retângulo para a posição correspondente
        if cupom["y"] > 425:
            cupom["x"] = random.randint(0, 450)
            cupom["y"] = random.randint(-700, -50)
            cupom["vy"] = 180.0
            cupom["funcao"] = random.choice([10,25,50,-10,-25])
            cupom["img_func"] = img_igual(cupom["funcao"])
            cupom["rect"].x = cupom["x"]
            cupom["rect"].y = cupom["y"]
def draw_cupom(cupom,funcao,tela):
    if funcao > 0:
        tela.blit(cupom["img_func"], cupom["rect"])
    else:
        tela.blit(cupom["img_func"], cupom["rect"])
def soma(num, total):
    total+= num
    return total