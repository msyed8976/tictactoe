import sys, random

turn_count = 1
last_move = None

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
                # print(f"key: {square} -- value: {self.squares[square][2]} -- width: {self.width} -- counted: {row_counted} -- row: {symbols_in_row} -- hstep: {horizontal_step}")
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
                # print(squares_counted, symbols_in_col, current_column, self.squares[square])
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

class piece:
    def __init__(self, symbol, user):
        self.symbol = symbol
        self.user = user

    def play(self, board):
        global last_move
        if self.user == True:
            y = input(f"Please select a ROW from {board.valid_rows}:\n")
            while y not in board.valid_rows:
                y = input(f"Invalid input! Please select a ROW from {board.valid_rows}:\n")
            x = input(f"Please select a COLUMN from {board.valid_columns}:\n")
            while x not in board.valid_columns:
                x = input(f"Invalid input! Please select a COLUMN from {board.valid_columns}:\n")
            if f"({x}, {y})" in board.occupied:
                while f"({x}, {y})" in board.occupied:
                    print("Occupied space! Try again:\n")
                    y, x = input("ROW:\n"), input("COLUMN:\n")
            if f"({x}, {y})" not in board.occupied:
                board.squares[f"({x}, {y})"][2] = self.symbol
                board.occupied.append(f"({x}, {y})")
                board.draw()
                board.check()
                last_move = f"({x}, {y})"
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
                board.check()
                last_move = f"({x}, {y})"

def main():
    global turn_count
    tictactoe = board(3, 3)
    mode = input("=============\nWelcome to tic-tac-toe!\n=============\nWould you like to play with [1] or [2] player(s)?\n")
    while mode != "1" and mode != "2":
        mode = input("Please specify either [1] or [2]:\n")
    if mode == "1":
        print("\n>>> You will be X, and the CPU will be O. You play first! <<<\n")
        x = piece("X", True)
        o = piece("O", False)
    if mode == "2":
        print("\n>>> Starting two-player mode. X plays first! <<<\n")
        x = piece("X", True)
        o = piece("O", True)
    tictactoe.get_squares()
    tictactoe.draw()
    while turn_count <= (tictactoe.height * tictactoe.width):
        print(f"Current TURN: {turn_count}")
        if turn_count % 2 != 0:
            print(f"Current PLAYER: [X]\n=============\n")
            x.play(tictactoe)
            turn_count += 1
        else:
            print(f"Current PLAYER: [O]\n=============\n")
            o.play(tictactoe)
            turn_count += 1
    sys.exit(0)

main()
