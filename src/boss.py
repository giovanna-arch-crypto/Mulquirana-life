dialogosP = [
#1
[
    "a) Seu mercado é muito é FALIDO",
    "b) O CLIENTE SEMPRE TEM RAZÃO!!!!!!!!",
    "c) EU VOU CHAMAR A POLÍCIA AGOURAMMM"
],
#2
[
    "1. Você não manda em mim >:(",
    "2. EU VOU QUEBRAR É A SUA CARA",
    "3. Cadê a regra que eu não tô vendo?"
],
#3
[
    "1. VOCÊ ME CHAMOU DE QUEE??? REPETE",
    "2. diferente de você, eu tenho consciência do meu DINHERO",
    "3. SOU MUQUIRANA RAIZ, ME RESPEITE"
],
#4
[
    "1. QUEM PRECISA DE CASA QUANDO A RUA É DE GRAÇA?",
    "2. SE TU NÃO SABE COMO CUIDAR DOS SEUS CLIENTES, ERA MELHOR TER FECHADO ESSA LOJA!",
    "3. você tá me chamando de POBRE??!!!"
],
#5
[
    "1. [atacar]",
    "2. [fugir com as compras]",
    "3. e eu vou tacar fogo nessa sua loja imunda" 
]
]
dialogosB = [
"A regra do mercado é usar, no máximo, 10 cupons, NÃO É PRA USAR ESSA QUANTIDADE!!",
"Você não pode quebrar a regra do mercado!!",
"Se você veio pra cá pra ser mão de vaca, veio pro canto errado!",
"Se você tá dura, era melhor ter ficado em casa!",
"Você é louca! Eu vou chamar a polícia!!!"
]

from .vida import Sistema_Vida, Sistema_Vida_Boss
import random
import pygame

#fundo
backgroundBoss = pygame.image.load("Mulquirana-life/assets/backgrounds/gerente-bravo.jpg")
backgroundBoss = pygame.transform.scale(
    backgroundBoss,
    (800, 600)
)
fonte = pygame.font.Font(None, 25)
#cores
preto = (0, 0, 0)
vermelho = (180, 30, 30)
verde = (0, 100,0)

vidas = [3,3] #o primeiro é do player, o segundo é do boss
rollP = 0 #rolagem do player
rollB = 0 #rolagem do boss
rolagem = False
rolados = False
partida = 1
part = 0

def Sistema_Boss_Fight():
    global rollP, rollB, rolagem, rolados, partida, part #global faz a função pegar variáveis que estão fora dela
    if rolagem == True:
        rollP = random.randint(1, 20) #rolagem do player
        rollB = random.randint(1,20) #rolagem do boss
        while rollP == rollB:
            rollP = random.randint(1, 20) #rolagem do player
            rollB = random.randint(1,20) #rolagem do boss
        rolagem = False
        rolados = True
    if partida > 5:
        return
    if rollP > rollB:
        print(dialogosB[part])
        for i in range(3):
            print(dialogosP[part][i])
        resposta = int(input("Escolha sua resposta digitando 1, 2 ou 3:"))
        fala = resposta - 1
        vidas[1] = Sistema_Vida_Boss(vidas[1])
    else:
        print(dialogosB[part])
        vidas[0] = Sistema_Vida(vidas[0])
        if vidas[0] == 0:
            print(f"Você perdeu! O gerente tirou {rollB}, e você só tirou {rollP}")
    partida += 1
    part += 1
    if part == 5:
        part -= 1
    
def desenhar_boss(tela):
    tela.blit(backgroundBoss, (0,0))
    texto = fonte.render(dialogosB[part], True, preto)
    tela.blit(texto, (30,40))
    VP = fonte.render (f"Vida: {vidas[0]}", True, preto)
    VB = fonte.render (f"Vida: {vidas[1]}", True, vermelho)
    tela.blit(VP, (700, 500))
    tela.blit(VB, (700,100))
    if rolados == True:
        tP = fonte.render(f"Jogador: {rollP}", True, preto)
        tB = fonte.render(f"Gerente: {rollB}", True, vermelho)
        tela.blit(tP, (10,500))
        tela.blit(tB, (10,100))