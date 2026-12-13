import pygame
style_sprite = pygame.image.load("assets/backgrounds/style_sheet_mulkirana_limpo.png").convert_alpha()

LARG_frame = style_sprite.get_width() // 8
ALT_frame = style_sprite.get_height() // 3     

def carregar_muquirana(linha, quantd):
    frames = []
    for coluna in range (quantd):
        x = coluna * LARG_frame
        y = linha * ALT_frame

        frame = style_sprite.subsurface((x, y, LARG_frame, ALT_frame)
)

        frame = pygame.transform.scale(frame,(220, 246))
        frames.append(frame)
    return frames

#animações da mulkirana/player
parado = carregar_muquirana (0, 6)
correndo_direita = carregar_muquirana(1, 8)
correndo_esquerda = carregar_muquirana (2, 8)

Player = {
    #posições
    "x" : 300,
    "y" : 350,
    #dimensões
    "largura": 150,
    "altura": 200,
    #velocidade
    "velocidade": 6.6,
    "animacoes": {
        "parado" : parado,
        "correndo_direita" : correndo_direita,
        "correndo_esquerda" : correndo_esquerda,
    },
    "acao" : "parado",
    "frame_atual": 0, 
    "tempo_animacao" : 0,
    "direcao": "direita",
    }
    #retangulo
Player["rect"] = pygame.Rect(
    Player["x"],
    Player["y"],
    Player["largura"],
    Player["altura"],
    )

        #movimentação
def move(p):
        #movimentação A D
        teclas = pygame.key.get_pressed()
        if teclas [pygame.K_d]:
            p["rect"].x += p["velocidade"]
            p["acao"] = "correndo_direita"
            p["direcao"] = "direita"
        if teclas [pygame.K_a]:
            p["rect"].x -= p["velocidade"]
            p["acao"] = "correndo_esquerda"
            p["direcao"] = "esquerda"
        #bordas
        if p["rect"].left < 0:
            p["rect"].left = 0
        if p["rect"].right > 550:
            p["rect"].right = 550
        if p["rect"].top < 0:
            p["rect"].top = 0
        if p["rect"].bottom > 600:
            p["rect"].bottom = 600
        if teclas [pygame.K_d]:
            Player["acao"] = "correndo_direita"
        elif teclas [pygame.K_a]:
            Player ["acao"] = "correndo_esquerda"
        else:
            Player["acao"] = "parado"

def animar (Player, dt):
    frames = Player["animacoes"][Player["acao"]]    
    Player["tempo_animacao"] += dt
    if Player["tempo_animacao"] >= 0.1:
        Player["tempo_animacao"] = 0
        Player["frame_atual"] += 1
    if Player["frame_atual"] >= len(frames):
        Player["frame_atual"] = 0

    #desenha o personagem na tela
def draw(Player, tela):
    frames = Player["animacoes"][Player["acao"]]
    if Player["frame_atual"] >= len(frames):
        Player["frame_atual"] = 0
    imagem = frames[Player["frame_atual"]]
    if Player["acao"] == "parado" and Player["direcao"] == "esquerda":
        imagem = pygame.transform.flip(imagem, True, False)
    tela.blit(imagem, (Player["rect"].x - 50, Player["rect"].y - 0))
    pygame.draw.rect(tela, (255, 0, 0), Player["rect"], 2)