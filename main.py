import pygame
from classe_item import Item
from classe_jogador import Jogador

pygame.init()

#Constrindo a tela
tela = pygame.display.set_mode((1100,700))
pygame.display.set_caption("Pega Item - Poderes")

FUNDO = pygame.image.load("src/img/fundo/Fundo.jpg")
FUNDO = pygame.transform.scale(FUNDO,(1100,700))

#Criando um jogador
godofredo = Jogador()

#Criando lista de inimigos
lista_inimigos = [Item(pygame.transform.scale_by(pygame.image.load("src/img/inimigo/inimigo_01.png"), 0.1)),
                  Item(pygame.transform.scale_by(pygame.image.load("src/img/inimigo/inimigo_01.png"), 0.1))]

#Criando lista de bonus
lista_bonus = [Item(pygame.transform.scale_by(pygame.image.load("src/img/bonus/bonus_01.png"), 0.03)),
               Item(pygame.transform.scale_by(pygame.image.load("src/img/bonus/bonus_01.png"), 0.03)),
               Item(pygame.transform.scale_by(pygame.image.load("src/img/bonus/bonus_01.png"), 0.03)),
               Item(pygame.transform.scale_by(pygame.image.load("src/img/bonus/bonus_01.png"), 0.03)),
               Item(pygame.transform.scale_by(pygame.image.load("src/img/bonus/bonus_01.png"), 0.03))]

#Configurando a fonte
fonte = pygame.font.SysFont("Segoe UI Emoji",48)

#Criando um relogio para controlar o FPS
clock = pygame.time.Clock()

###### Variaveis para o controlar a duração do poder #########
tempo_inicio_poder = 0
poder_ativo = False
fonte_poder = pygame.font.SysFont("Segoe UI Emoji", 100)

#Placares
total_vidas = 4
vida_atual = total_vidas
pontuacao = 0

rodando = True
while rodando:
    #Tratando eventos
    eventos = pygame.event.get()
    for evento in eventos:
        if evento.type == pygame.QUIT:
            rodando = False

    teclas_pressionadas = pygame.key.get_pressed()
    
    tela.blit(FUNDO,(0,0))
    
    #Placar de vida
    texto_vida = fonte.render(f"❤"*vida_atual + "🤍"*(total_vidas-vida_atual), True, (255, 255, 255))
    tela.blit(texto_vida, (1090-texto_vida.get_width(), 10))
    
    #Placar de pontos
    texto_pontuacao = fonte.render(f"Pontos: {pontuacao}", True, (255, 255, 255))
    tela.blit(texto_pontuacao, (10, 10))
    
    #Movimentando o jogador
    godofredo.andar(teclas_pressionadas)
    godofredo.mostrar(tela)
    
    ###### Verifica se ele apertou espaço para ativar o poder ######
    if teclas_pressionadas[pygame.K_SPACE] and not poder_ativo:
        poder_ativo = True  # Ativa o poder
        tempo_inicio_poder = pygame.time.get_ticks() # Armazena o tempo de início do poder
        
    ##### Verifica se o poder está ativo e se já passou o tempo de duração (5 segundos) ######
    if poder_ativo == True:
        tempo_decorrido = int((pygame.time.get_ticks() - tempo_inicio_poder)/1000) # Calcula o tempo decorrido em segundos
        texto_tempo = fonte_poder.render(f"{tempo_decorrido}", True, (255, 100, 100))
        tela.blit(texto_tempo, (500, 200))
        if tempo_decorrido >= 5: # 5 segundos
            poder_ativo = False # Desativa o poder
            for bonus in lista_bonus: # Reseta a velocidade horizontal dos bônus
                bonus.velocidade_x = 0
    
    #Movimentando os inimigos
    for inimigo in lista_inimigos:
        inimigo.movimenta()
        inimigo.desenhar(tela)
        #Verificando colisão entre jogador e inimigo
        if godofredo.mascara.overlap(inimigo.mascara, (inimigo.pos_x - godofredo.pos_x, inimigo.pos_y - godofredo.pos_y)):
            inimigo.voltar()
            godofredo.voltar()
            vida_atual = vida_atual - 1
            
    
    #Movimentando os bonus
    for bonus in lista_bonus:
        ######### Se o poder estiver ativo, calcula a velocidade horizontal para o bônus se mover em direção ao jogador #########
        if poder_ativo == True:
            offset_x = godofredo.pos_x - bonus.pos_x
            offset_y = godofredo.pos_y - bonus.pos_y
            if offset_y != 0: # Evita divisão por zero
                bonus.velocidade_x = offset_x * bonus.velocidade_y/offset_y
            
        bonus.movimenta()
        bonus.desenhar(tela)
        #Verificando colisão entre jogador e bonus
        if godofredo.mascara.overlap(bonus.mascara, (bonus.pos_x - godofredo.pos_x, bonus.pos_y - godofredo.pos_y)):
            bonus.voltar()
            pontuacao = pontuacao + 1
        
    #Atualizando a tela
    pygame.display.update()

    #Regulando o FPS
    clock.tick(60)
