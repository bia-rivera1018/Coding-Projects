from random import random
 # link to vid - https://youtu.be/i7kLZm__Bcc
import pygame
cell_size = 32
columns=20
rows=16
widith=columns*cell_size # the height and the widith get the 640 and the 512 located in the screen tp get the correct size!
height=rows*cell_size


def main():
    try:
        pygame.init()
        # You can draw the mole with this snippet:
        # screen.blit(mole_image, mole_image.get_rect(topleft=(x,y)))
        mole_image = pygame.image.load("mole.png")
        screen = pygame.display.set_mode((640, 512))
        clock = pygame.time.Clock()

        #me adding

        mole_row=0
        mole_col=0

        running = True
        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
        #mousey clicks
                if event.type == pygame.MOUSEBUTTONDOWN:
                    mx, my = event.pos #lowkey tabbed this
                    #current spot of mole
                    x_m=mole_col*cell_size
                    y_m=mole_row*cell_size
                    rect_m=mole_image.get_rect(topleft=(x_m, y_m))
                    #clicked mole
                    if rect_m.collidepoint(mx, my):
                        mole_row=int(random()*rows) #this makes sure that the next spot is random and can be anywhere on the grid
                        mole_col=int(random()*columns)

            screen.fill("light green")
            #drawin the actual grid
            for i in range(columns+1):
                x=i*cell_size
                pygame.draw.line(screen, "blue",(x,0),(x,height))
            for j in range(rows+1):
                y=j*cell_size
                pygame.draw.line(screen, "blue",(0,y),(widith,y))
            #time to draw to mole itself
            x_m=mole_col*cell_size
            y_m=mole_row*cell_size
            screen.blit(mole_image, mole_image.get_rect(topleft=(x_m, y_m)))


            pygame.display.flip()
            clock.tick(60)
    finally:
        pygame.quit()


if __name__ == "__main__":
    main()
