import random
from gametrack import LAST_MOVE

class piece:
    def __init__(self, symbol, user):
        self.symbol = symbol
        self.user = user

    def play(self, board):
        global LAST_MOVE

        if self.user == True:
            y = input(f"Please select a ROW from {board.valid_rows}:\n")
            while y not in board.valid_rows:
                y = input(f"Invalid input! Please select a ROW from {board.valid_rows}:\n")

            x = input(f"Please select a COLUMN from {board.valid_columns}:\n")
            while x not in board.valid_columns:
                x = input(f"Invalid input! Please select a COLUMN from {board.valid_columns}:\n")

            if f"({x}, {y})" in board.occupied:
                while f"({x}, {y})" in board.occupied:
                    print("\nOccupied space! Try again:\n")
                    y, x = input(f"Please select a ROW from {board.valid_rows}:\n"), input(f"Please select a COLUMN from {board.valid_columns}:\n")

            if f"({x}, {y})" not in board.occupied:
                board.squares[f"({x}, {y})"][2] = self.symbol
                board.occupied.append(f"({x}, {y})")
                board.draw()
                board.check(0)
                board.check(1)
                LAST_MOVE = f"({x}, {y})"

        if self.user == False:
            y = random.randrange(1, board.height + 1)
            x = random.randrange(1, board.width + 1)

            if f"({x}, {y})" in board.occupied:
                while f"({x}, {y})" in board.occupied:
                    y = random.randrange(1, board.height)
                    x = random.randrange(1, board.width)

            if f"({x}, {y})" not in board.occupied:
                board.squares[f"({x}, {y})"][2] = self.symbol
                board.occupied.append(f"({x}, {y})")
                board.draw()
                board.check(0)
                board.check(1)
                LAST_MOVE = f"({x}, {y})"
