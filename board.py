import sys
from gametrack import *

class board:
    def __init__(self, height, width):
        self.height = height
        self.width = width

        board.valid_rows = []
        for n in range(1, self.height + 1):
            self.valid_rows.append(f"{n}")
        board.valid_columns = []
        for n in range(1, self.width + 1):
            self.valid_columns.append(f"{n}")

        self.square_total = self.width * self.height
        self.squares = {}
        self.occupied = []

    def get_squares(self):
        current_x = 1
        current_y = 1

        for square in range(0, self.square_total):
            self.squares[f"({current_x}, {current_y})"] = [current_x, current_y, "!!"]
            current_x += 1
            if current_x == (self.width + 1):
                current_x = 1
                current_y += 1

    def draw(self):
        print("=============\n")

        for square in self.squares:
            print(f"[ {self.squares[square][2]} ]", end=" ")
            if self.squares[square][0] == (self.width):
                print("\n")

        print("=============")

    def check(self, index):
        symbols_in_line = {}
        current_line = 1
        squares_counted = 0
        loop_counter = 1

        if self.width > self.height:
            dimension = self.width
        if self.height >= self.width:
            dimension = self.height

        while squares_counted <= self.square_total and loop_counter <= dimension:
            for square in self.squares:
                if self.squares[square][index] == current_line:
                    if self.squares[square][2] in symbols_in_line:
                        symbols_in_line[f"{self.squares[square][2]}"] += 1
                    if self.squares[square][2] not in symbols_in_line:
                        symbols_in_line[f"{self.squares[square][2]}"] = 1

                squares_counted += 1

                if squares_counted == self.square_total:
                    if "X" in symbols_in_line:
                        if "O" not in symbols_in_line and "!!" not in symbols_in_line:
                                print(f">>> GAME WON! Congratulations to X! <<<")
                                sys.exit(0)
                    if "O" in symbols_in_line:
                        if "X" not in symbols_in_line and "!!" not in symbols_in_line:
                                print(f">>> GAME WON! Congratulations to O! <<<")
                                sys.exit(0)

                    symbols_in_line.clear()

                    current_line += 1
                    loop_counter += 1
                    squares_counted = 0
