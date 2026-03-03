import pygame

class Cell:
    WIDTH = 540
    HEIGHT= 540
    CELL_SIZE= 540//9
    def __init__(self, value, row, col, screen):
        self.original_value = value
        self.value = value
        self.row= row
        self.col = col
        self.screen = screen
        self.sketched_value= 0
        self.is_selected = False
        if value !=0:
            self.is_original= True
        else:
            self.is_original = False

    def set_cell_value(self, value):
        self.value = value

    def set_sketched_value(self, value):
        self.sketched_value = value

    def draw(self):
        hor=30
        ver=50
        pos_x= hor+self.col* Cell.CELL_SIZE
        pos_y= ver+self.row* Cell.CELL_SIZE
        if self.is_selected:
            color = (255,0,0)
        else:
            color = (0,250,0)

        pygame.draw.rect(self.screen, color, (pos_x, pos_y,Cell.CELL_SIZE , Cell.CELL_SIZE),1)
        if self.value != 0:
            font = pygame.font.SysFont("Arial", 30)
            text = font.render(str(self.value), True, (0, 0, 250))
            self.screen.blit(text, (pos_x + 5, pos_y + 5))
        elif self.sketched_value != 0:
            font = pygame.font.SysFont("Arial", 30)
            text = font.render(str(self.sketched_value), True, (128, 128, 128))
            self.screen.blit(text, (pos_x +5, pos_y+5))