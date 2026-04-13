import pygame
import sys

pygame.init()

WIDTH = 1000
HEIGHT = 600

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("MIRRORING")


BLACK = (0, 0, 0)
SLATE_GRAY = (112, 128, 144)
MUTED_GOLD = (218, 165, 32)
RED = (200, 0, 0)
DARK_RED = (139, 0, 0)

font = pygame.font.SysFont(None, 225)

class pemain:

    def __init__(self, x, y, color) :
        self.x = x
        self.y = y
        self.width = 30
        self.height = 30
        self.speed = 0.1
        self.color = color
        
    def move(self, keys):
        if keys[pygame.K_a]:
            self.x -= self.speed
        if keys[pygame.K_d]:
            self.x += self.speed
        if keys[pygame.K_s]:
            self.y += self.speed
        if keys[pygame.K_w]:
            self.y -= self.speed
            
    def batas(self):
        if self.x < 0:
            self.x = 0
        if self.x > WIDTH - self.width:
            self.x = WIDTH - self.width
        if self.y < 0:
            self.y = 0
        if self.y > 260:
            self.y = 260
            
    def get_rect(self):
        return pygame.Rect(self.x, self.y, self.width, self.height)

    def draw(self, surface):
        pygame.draw.rect(surface, self.color,
                            (self.x, self.y, self.width, self.height))

class pemainMirror(pemain):
    
    def move(self, keys):
        if keys[pygame.K_a]:
            self.x -= self.speed
        if keys[pygame.K_d]:
            self.x += self.speed
        if keys[pygame.K_s]:
            self.y -= self.speed
        if keys[pygame.K_w]:
            self.y += self.speed
    
    def batas(self):
        if self.x < 0:
            self.x = 0
        if self.x > WIDTH - self.width:
            self.x = WIDTH - self.width
        if self.y > HEIGHT - self.height:
            self.y = HEIGHT - self.height
        if self.y < 310:
            self.y = 310

class obstacle:
    def __init__(self, x, y, width, height, color) :
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.color = color
    
    def get_rect(self):
        return pygame.Rect(self.x, self.y, self.width, self.height)
        
    def draw(self, surface):
        pygame.draw.rect(surface, self.color,
                            (self.x, self.y, self.width, self.height))

            

player1 = pemain(0, 120, MUTED_GOLD)
player1_mirror = pemainMirror(0, 450, SLATE_GRAY)
pembatas = obstacle(0, 290, WIDTH, 20, BLACK)
enemies = [
    obstacle(100, 0, 30, 150, RED),
    obstacle(100, 220, 30, 70, RED ),
    obstacle(170, 310, 30, 250, DARK_RED), 
    
    obstacle(240, 0, 30, 60, RED),
    obstacle(240, 110, 30, 180, RED),
    obstacle(310, 310, 30, 30, DARK_RED),
    obstacle(310, 380, 30, 220, DARK_RED),
    
    obstacle(380, 0, 30, 130, RED),
    obstacle(380, 170, 30, 120, RED),
    obstacle(450, 310, 30, 170, DARK_RED),
    obstacle(450, 520, 30, 80, DARK_RED),

    obstacle(520, 0, 30, 200, RED),
    obstacle(520, 240, 30, 50, RED),
    obstacle(590, 310, 30, 230, DARK_RED),
    obstacle(590, 580, 30, 20, DARK_RED),

    obstacle(660, 0, 30, 100, RED),
    obstacle(660, 140, 30, 150, RED),
    obstacle(730, 310, 30, 110, DARK_RED),
    obstacle(730, 460, 30, 140, DARK_RED),

    obstacle(800, 40, 30, 250, RED),
    obstacle(870, 310, 30, 155, DARK_RED),
    obstacle(870, 500, 30, 100, DARK_RED)
]

game_over = False
game_win = False
running = True
while running:
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    keys = pygame.key.get_pressed()
    if not game_over and not game_win:
        player1.move(keys)
        player1.batas()
        player1_mirror.move(keys)
        player1_mirror.batas()
        
        for obs in enemies:
            if player1.get_rect().colliderect(obs.get_rect()) or \
             player1_mirror.get_rect().colliderect(obs.get_rect()):
                game_over = True
        if player1.x >= WIDTH - player1.width:
            game_win = True
    
    pygame.draw.rect(screen, player1_mirror.color, (0, 0, WIDTH, HEIGHT // 2))
    pygame.draw.rect(screen, player1.color, (0, HEIGHT // 2, WIDTH, HEIGHT // 2))
    pembatas.draw(screen)
    for obs in enemies:
        obs.draw(screen)
    
    player1.draw(screen)
    player1_mirror.draw(screen)
    
    if game_over:
        text_kalah = font.render("GAME OVER",
                           True, (0, 0, 0))
        screen.blit(text_kalah, (25, 70))
        screen.blit(text_kalah, (25, 370))
    if game_win:
        text_atas = font.render("WINNERS!!!!",
                           True, MUTED_GOLD)
        screen.blit(text_atas, (25, 70))
        text_bawah = font.render("WINNERS!!!!",
                           True, SLATE_GRAY)
        screen.blit(text_bawah, (25, 370))
    pygame.display.flip()
    
pygame.quit()
sys.exit()