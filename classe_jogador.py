import pygame

class Jogador:

    def __init__(self):
        self.lista_sprites = [pygame.image.load("src/img/jogador/jogador_01.png"),
                         pygame.image.load("src/img/jogador/jogador_02.png"),
                         pygame.image.load("src/img/jogador/jogador_03.png")]
        
        contador =0
        for sprite in self.lista_sprites:
            self.lista_sprites[contador] = pygame.transform.scale_by(sprite,3)
            contador = contador + 1
        
        self.sprite_atual = 0
        
        self.imagem = self.lista_sprites[self.sprite_atual]

        self.pos_x = 0
        self.pos_y = 450
        
        self.velocidade = 10

        self.mascara = pygame.mask.from_surface(self.imagem)
        
        self.poder_ativo = False
    

    def andar(self, teclas_pressionadas):
        #TROCA DE SPRITE
        if teclas_pressionadas[pygame.K_LEFT] or teclas_pressionadas[pygame.K_RIGHT]:
                self.sprite_atual = self.sprite_atual + 0.2
                if self.sprite_atual > len(self.lista_sprites)-1:
                    self.sprite_atual = 0
                    
        if teclas_pressionadas[pygame.K_LEFT]:
            if self.pos_x > 0:
                self.pos_x = self.pos_x - self.velocidade
                self.imagem = pygame.transform.flip(self.lista_sprites[int(self.sprite_atual)], True, False)
                self.mascara = pygame.mask.from_surface(self.imagem)     
                
        if teclas_pressionadas[pygame.K_RIGHT]:
            if self.pos_x < 1100-self.imagem.get_width():
                self.pos_x = self.pos_x + self.velocidade
                self.imagem = self.lista_sprites[int(self.sprite_atual)]
                self.mascara = pygame.mask.from_surface(self.imagem)
        
        if self.poder_ativo == True:
            self.imagem.set_alpha(128) #Deixa o jogador semi-transparente quando o poder estiver ativo
                
    def mostrar(self, tela):
        tela.blit(self.imagem,(self.pos_x,self.pos_y))
        
    def voltar(self):
        self.pos_x = 0
        self.pos_y = 450
        
    def ficar_invisivel(self, modo_invisivel: bool):
        if modo_invisivel == True:
            for sprite in self.lista_sprites:
                sprite.set_alpha(128) #Deixa o jogador semi-transparente quando o poder estiver ativo
        else:
            for sprite in self.lista_sprites:
                sprite.set_alpha(255) #Volta a opacidade do jogador para o normal