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

    def check(self):
        horizontal_step = 1
        symbols_in_row = []
        symbols_in_col = {}
        row_counted = 0
        squares_counted = 0
        current_column = 1
        loop_counter = 1

        for square in self.squares:
            while self.squares[square][0] == horizontal_step and row_counted <= self.width:
                if self.squares[square][2] not in symbols_in_row:
                    symbols_in_row.append(self.squares[square][2])

                row_counted += 1

                if row_counted == self.width:
                    while row_counted == self.width:
                        if len(symbols_in_row) == 1 and "!!" not in symbols_in_row:
                            print(f">>> GAME WON! Congratulations to {symbols_in_row}! <<<")
                            sys.exit(0)
                        else:
                            row_counted = 0
                            horizontal_step = 0
                            symbols_in_row = []

                horizontal_step += 1

        while squares_counted <= self.square_total and loop_counter <= self.height:
            for square in self.squares:
                if self.squares[square][0] == current_column:
                    if self.squares[square][2] in symbols_in_col:
                        symbols_in_col[f"{self.squares[square][2]}"] += 1
                    if self.squares[square][2] not in symbols_in_col:
                        symbols_in_col[f"{self.squares[square][2]}"] = 1

                squares_counted += 1

                if squares_counted == self.square_total:
                    if "X" in symbols_in_col:
                        if "O" not in symbols_in_col and "!!" not in symbols_in_col:
                                print(f">>> GAME WON! Congratulations to X! <<<")
                                sys.exit(0)
                    if "O" in symbols_in_col:
                        if "X" not in symbols_in_col and "!!" not in symbols_in_col:
                                print(f">>> GAME WON! Congratulations to O! <<<")
                                sys.exit(0)

                    symbols_in_col.clear()

                    current_column += 1
                    loop_counter += 1
                    squares_counted = 0
