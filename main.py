import pygame
pygame.init()
s=pygame.display.set_mode((500,500))
c1,c2=(255,0,0),(0,0,255)
pygame.time.set_timer(pygame.USEREVENT+1,1000)
while 1:
    for e in pygame.event.get():
        if e.type==pygame.QUIT:exit()
        if e.type==pygame.USEREVENT+1:
            c1,c2=((255,255,0),(0,255,255)) if c1==(255,0,0) else ((255,0,0),(0,0,255))
    s.fill((0,0,0))
    pygame.draw.rect(s,c1,(100,200,50,50))
    pygame.draw.rect(s,c2,(300,200,50,50))
    pygame.display.flip()