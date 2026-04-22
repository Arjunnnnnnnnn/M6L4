import pygame

pygame.init()

w,h=700,600
step=25
a=pygame.display.set_mode((w,h))
image=pygame.transform.scale(pygame.image.load('image.png'),(w,h))
font_size=64
txt=pygame.font.SysFont('Times New Roman', font_size)
x=250
y=250
win=False
run=True
while run:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            run=False
    a.blit(image,(0,0))
    p1=pygame.draw.rect(a, (25,25,25), pygame.Rect(x,y,50,50))
    for event in pygame.event.get():
        if event.type==pygame.KEYDOWN:
            if event.key==pygame.K_UP:
                y-=step
            if event.key==pygame.K_DOWN:
                y+=step
            if event.key==pygame.K_RIGHT:
                x+=step
            if event.key==pygame.K_LEFT:
                x-=step
    
    
    p2=pygame.draw.rect(a, (255,0,0), pygame.Rect(340,222,50,50))
    if p1.colliderect(p2):
        win=True
             
    if win:
        msg=txt.render('GAME OVER', True, (0,0,0))
        a.blit(msg, (300,0)) 
        

    pygame.display.update()
    

pygame.quit()  