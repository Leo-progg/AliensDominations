from operator import truediv

import pygame

print('Setup Start')
pygame.init()

window = pygame.display.set_mode((800, 600))
print('Setup Finish')

print('Loop Start')
while True:

    # chegar todos os eventos
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit() #fechar janela
            quit() #fechar game teste
            


