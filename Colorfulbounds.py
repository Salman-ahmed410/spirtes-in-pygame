import pygame 

def main():
    pygame.init()
    screenw,screenh = 320,240
    screen = pygame.display.set_mode((screenw,screenh))
    pygame.display.set_caption('color changing sprite')


    colors = {

        'red':(255,0,0),
        'green':(0,255,0),
        'yellow':(255,255,0),
        'skyblue':(135,206,235),
        'orange':(255,165,0),
        'pink':(255,192,203)

    }
    currentColor = colors['orange']
    x,y = 0,0
    spritew,spriteh = 100,100
    
    clock = pygame.time.Clock()

    done = False 

    while not done:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                done = True

        pressed = pygame.key.get_pressed()
        if pressed[pygame.K_a] :  x = x-5
        if pressed[pygame.K_d] :  x = x+5
        if pressed[pygame.K_w] :  y = y+5
        if pressed[pygame.K_s] :  y = y-5

        x = min(max(0,x),screenw-spritew)
        y = min(max(0,y),screenh-spriteh)

        if x == 0 : currentColor = colors['red']
        elif x == screenw-spritew : currentColor = colors['green']
        elif y == 0 : currentColor = colors['yellow']
        elif y == screenh-spriteh : currentColor = colors['skyblue']
        else : currentColor = colors['orange']

        screen.fill((0,0,0))
        pygame.draw.rect(screen,currentColor,(x,y,spritew,spriteh))
        pygame.display.flip()
        clock.tick(60)
pygame.quit()

if  __name__ == '__main__':
    main()