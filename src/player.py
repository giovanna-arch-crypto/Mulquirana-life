import pygame
style_sprite = pygame.image.load("Mulquirana-life/assets/backgrounds/style_sheet_mulkirana_limpo.png").convert_alpha()

LARG_frame = style_sprite.get_width() // 8
ALT_frame = style_sprite.get_height() // 3     

def carregar_muquirana(linha, quantd):
    frames = []
    for coluna in range (quantd):
        x = coluna * LARG_frame
        y = linha * ALT_frame

        frame = style_sprite.subsurface((x, y, LARG_frame, ALT_frame)
)

        frame = pygame.transform.scale(frame,(200, 226))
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
    "largura": 200,
    "altura": 226,
    #velocidade
    "velocidade": 10,
    "animacoes": {
        "parado" : parado,
        "correndo_direita" : correndo_direita,
        "correndo_esquerda" : correndo_esquerda,
    },
    "acao" : "parado",
    "frame_atual": 0, 
    "tempo_animacao" : 0,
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
        if teclas [pygame.K_a]:
            p["rect"].x -= p["velocidade"]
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
    tela.blit(imagem, Player["rect"])