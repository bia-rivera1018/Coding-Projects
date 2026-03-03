import sys
import pygame

from sudoku_generator import *
from board import *
from cell import *

pygame.init() #starts Pygame
screen = pygame.display.set_mode((600,700)) # the window where everything comes
pygame.display.set_caption("Sudoku")  # this sets the title bar text

game_font=pygame.font.SysFont("Arial", 30)
med_game_font=pygame.font.SysFont("Arial", 20)


def create_button(text,a,b,width,height):
    rectangle_button = pygame.draw.rect(screen,(255,150,50),(a,b,width,height)) #where to draw your game, color of the rectangle, and shape/position of the rectangle
    label = med_game_font.render(text,True,(0,0,0)) #font decided is drawn onto a little image, text is the level, true make smooth edges with black text
    screen.blit(label,(a+15,b+10)) #blit means drawing - first place an image on the screen with the test image made and where to draw to the text/level
    #the 15 and 10 moves the a and b form the corner of the button to the inside of the button

    return rectangle_button

#time to actual draw the button
def create_start_screen():
    screen.fill((255,0,255)) #this makes the screen all white
    welcome_title = game_font.render("Welcome to Sudoku",True,(250,0,0)) #this makes the opening text we want with smooth edges because of the true as the color black
    #so apparently from my research - true makes words smooth where false makes words pixelly like an early 90's game
    screen.blit(welcome_title,(130,100)) #places the text onto the screen at the position 130 and 100 - might change this later if it isnot centered
    level_text=med_game_font.render("Select Game Mode:",True,(0,250,0)) #creates smooth text in all black
    screen.blit(level_text,(180,200)) #this makes that text below the centered
    create_button("EASY",200,270,200,50)
    create_button("MEDIUM",200,340,200,50) #this creates the buttons for each mode with different locations
    create_button("HARD",200,410,200,50)

#now creating the win and lose screens
def create_win_screen():
    screen.fill((255,255,255)) #white screen
    win_title=game_font.render("Game Won!",True,(0,150,0)) #this makes the smooth text from above a darker green
    screen.blit(win_title,(190,200)) #where to place the image
    create_button("EXIT",230,350,150,60) #this makes the exit button at a specific position with a specific size

def create_lose_screen():
    screen.fill((255,255,255)) #white screen
    lose_title=game_font.render("Game Over :(",True,(200,0,0))  #This makes the smooth text
    screen.blit(lose_title,(170,200)) #where to place the loss screen
    create_button("RESTART",210,350,180,60)


#okay - now time to start the main loop
def main():
    mode="start"  #this can eventually become a different screen - but we will start with this screen
    board=None #this holds nothing but will later hold the board object from the board class from the other file
    #basically right now there is no board

    while True:
        for event in pygame.event.get(): # for every movement the player did look at those movements like a list
            if event.type == pygame.QUIT: #if the user is wanting to close the game in the list
                pygame.quit() # we are going to quit the system
                sys.exit()

            if mode=="start":
                if event.type == pygame.MOUSEBUTTONDOWN: #when the user clicks the mouse
                    a, b=event.pos #position of the mouse click

                    if 200 <= a <= 400 and 270 <= b <= 320: #this is clicked left side 200, top 270, 400 with 200 and 200 width with 270 botton and 50 top so in total 320
                        taken = 30 #This is the amount of empty cells in the EASY level which is 30
                        current_puzzle=generate_sudoku(9,taken) #a size 9 by 9 board with 30 empty boxes for the player to solve - sudoku duh

                        board=Board(540,540, screen, current_puzzle) #this will move the player to the game window AFTER clicking the Easy button displayed
                        mode="sudoku" #now we are in the easy game screen not the start

                #now for the medium level - which will look the smae but with more cells removed
                    elif 200 <= a <= 400 and 340 <= b <= 390: #do the math from the MEDIUM create_button
                        taken=40 #the amount of empty cells
                        current_puzzle=generate_sudoku(9,taken)
                        board=Board(600,600, screen, current_puzzle) #about the same but with some differences because it is still the same size puzzle
                        mode="sudoku" #sudoku board screen

                    #HARD MODE!!!
                    elif 200 <= a <= 400 and 410 <= b <= 460:
                        taken=50 #amount of cells removed
                        current_puzzle=generate_sudoku(9,taken)
                        board=Board(600,600, screen, current_puzzle)
                        mode="sudoku" #sudoku board screen - hard

            elif mode=="sudoku":
                if event.type == pygame.MOUSEBUTTONDOWN:
                    x,y=event.pos #takes the clicked position in pixels thn figures out which rows and columns that point belongs to and returns the row
                    clicked_pos=board.click(x,y) #this goes to the board class in the other file
                    if clicked_pos: #if clicked on a cell it gets put into an ordered pair and placed into the Board class
                        row,col=clicked_pos
                        board.select(row, col)


                if event.type == pygame.KEYDOWN:
                    if event.key==pygame.K_1: board.sketch(1) #If the player wants number 1 in the selected cell - it will place that number in the cell
                    if event.key==pygame.K_2: board.sketch(2)
                    if event.key==pygame.K_3: board.sketch(3)
                    if event.key==pygame.K_4: board.sketch(4)
                    if event.key==pygame.K_5: board.sketch(5) #the hashtag above is the same but varies with each number on each new line
                    if event.key==pygame.K_6: board.sketch(6)
                    if event.key==pygame.K_7: board.sketch(7)
                    if event.key==pygame.K_8: board.sketch(8)
                    if event.key==pygame.K_9: board.sketch(9)

                    if event.key==pygame.K_RETURN: #where the player clicks it will return nothing and or a location
                        row, col=board.selected_cell #this saves the row and column clicked
                        v=board.cells[row][col].sketched_value #this sketches the placed number from the cell into v - variable
                        board.place_number(v) #place that value in the cell into a valid number
                        board.update_board() #update the board - kinda explains itself
                        if board.is_full(): #we are using the function from the board class to check if it is fill
                            if board.check_board(): #checking the board by the rules of sudoku that each row and column is 1 - 9 and does not have duplicates
                                mode="win" #if the function is good - the player has won the game
                            else:
                                mode="lose" #the function was not valid so the player lost

            #going to the win screen after the checking of the function
            elif mode == "win":
                if event.type == pygame.MOUSEBUTTONDOWN: #player clicks the mouse
                    a,b=event.pos #the clicked position
                    if 230 <= a <= 380 and 350 <= b <= 410: #this is the numbers where the EXIT button is
                        pygame.quit() #close the pygame tab
                        sys.exit() #stops the code -obv

            elif mode == "lose":
                if event.type == pygame.MOUSEBUTTONDOWN: #player clicks
                    a,b=event.pos #the clicked position
                    if 210 <= a <= 390 and 350 <= b <= 410: #checks that clicked position - these numbers are for the RESTART button
                        mode="start" #this takes it back to the beginning

            #we are going to create the screen beginning actively used
            if mode == "start":
                create_start_screen() #if we are in start area- we are going to draw the start screen

            elif mode == "sudoku":
                screen.fill((200,220,255)) #if we are in the game screen with the different levels - we are going to draw the game screen - this color is light blue
                board.draw()

            elif mode == "win":
                create_win_screen() #this calls the function to create the win screen with all its buttons and items

            elif mode == "lose":
                create_lose_screen() #this calls the function to create the lose screen with the RESTART button and all its items

            pygame.display.update() #this will put everything we created onto the players screen

if __name__=="__main__":
    main()