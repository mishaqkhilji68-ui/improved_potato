import pygame
import sys
pygame.init()
width,height=800,600
l1=pygame.display.set_mode((width,height))
pygame.display.set_caption("Add Sprites Example")
white=(255,255,255)
blue=(0,0,255)
red=(255,0,0)
player=pygame.rect(100,100,60,60)
enemy=pygame.rect(400,300,80,60)
movement=5
running=True
while running:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            running=False
        keys=pygame.key.get_pressed()
        if keys[pygame.K_RIGHT]:
                player.x+=speed
        if keys[pygame.K_LEFT]:
                player.x-=speed
        if keys[pygame.K_UP]:
                player.y-=speed
        if keys[pygame.K_DOWN]:
                player.y+=speed
        l1.fill(white)
        pygame.draw.rect(l1,blue,player)
        pygame.draw.rect(l1,blue,enemy)
pygame.quit
