import pygame
from cell import Cell

class Board:
    def __init__(self,width,height,screen,difficulty):
        self.width = width
        self.height = height
        self.screen = screen
        self.difficulty = difficulty
        self.gap = 540 // 9
        self.selected = None
        self.cells = []

        for row in range(9):
            row_cells = []
            for col in range(9):
                value=difficulty[row][col]
                cell = Cell(difficulty[row][col], row, col, screen)
                row_cells.append(cell)
            self.cells.append(row_cells)

    def draw(self):
        board_x=30
        board_y=50
        gap = self.width // 9
        for i in range(0,10):
            if i % 3 == 0:
                thickness = 4
            else:
                thickness = 2

            pygame.draw.line(self.screen, (0, 250, 0),(board_x, board_y+i * gap), (540+board_x, board_y+i * gap), thickness)
            pygame.draw.line(self.screen, (0, 250, 0),(board_x+i * gap, board_y), (board_x+i * gap, 540+board_y), thickness)

        for row in self.cells:
            for cell in row:
                cell.draw()

    def select(self, row, col):
        for r in range(9):
            for c in range(9):
                self.cells[r][c].is_selected = False
        self.selected = (row,col)
        self.cells[row][col].is_selected = True

    def click(self, x,y):
        board_x=30
        board_y=50
        if not (board_x<=x <= board_x+540 and board_y<=y <=board_y+540):
            return None
        row = (y-board_x) // self.gap
        col = (x-board_y) // self.gap
        return (row, col)

    def clear(self):
        if self.selected:
            row, col = self.selected
            cell = self.cells[row][col]

            if not cell.is_original:
                cell.value = 0
                cell.sketched_value = 0

    def sketch(self, value):
        if self.selected:
            row, col = self.selected
            cell = self.cells[row][col]
            cell.sketched_value = value

    def place_number(self, value):
        if self.selected:
            row, col = self.selected
            cell = self.cells[row][col]

            if not cell.is_original:
                cell.value = value
                cell.sketched_value = 0

    def reset_to_original(self):
        for row in range(9):
            for col in range(9):
                cell = self.cells[row][col]

                cell.value = cell.original_value
                cell.sketched_value = 0
    def is_full(self):
        for i in self.cells:
            for k in i:
                if k.value == 0:
                    return False
        return True

    def update_board(self):
        self.board = [[cell.value for cell in row]for row in self.cells]

    def find_empty(self):
        r=0
        for row in self.cells:
            c=0
            for cell in row:
                if cell.value == 0:
                    return (r, c)
                c+=1
            r+=1
        return None

    def check_board(self):
        for r in range(9):
            list1=[]
            for c in range(9):
                if self.cells[r][c].value !=0:
                    if self.cells[r][c].value in list1:
                        return False
                    list1.append(self.cells[r][c].value)
        for c in range(9):
            list1 = []
            for r in range(9):
                if self.cells[r][c].value != 0:
                    if self.cells[r][c].value in list1:
                        return False
                    list1.append(self.cells[r][c].value)
        for square_r in range(0,9,3):
            for square_c in range(0,9,3):
                list1=[]
                for r in range(square_r, square_r+3):
                    for c in range(square_c, square_c+3):
                        if self.cells[r][c].value != 0:
                            if self.cells[r][c].value in list1:
                                return False
                            list1.append(self.cells[r][c].value)

        return True