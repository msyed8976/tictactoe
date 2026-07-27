import sys, random

turn_count = 1
last_move = None

class board:
    def __init__(self, height, width):
        self.height = height
        self.width = width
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
        print(f"Current turn: {turn_count}")
        for square in self.squares:
            print(f"[ {self.squares[square][2]} ]", end=" ")
            if self.squares[square][0] == (self.width):
                print("\n")
        #print(self.squares)

    def column_check(self):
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
                            print(f"!!!!! :: WIN? :: {symbols_in_row}")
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
                                print(f"!!!!! :: WIN? :: {symbols_in_col}")
                                sys.exit(0)
                    if "O" in symbols_in_col:
                        if "X" not in symbols_in_col and "!!" not in symbols_in_col:
                                print(f"!!!!! :: WIN? :: {symbols_in_col}")
                                sys.exit(0)
                    symbols_in_col.clear()
                    current_column += 1
                    loop_counter += 1
                    squares_counted = 0

    def get_state(self):
        horizontal_step = 1
        symbols_in_row = []
        vertical_step = 1
        symbols_in_col = []
        row_counted = 0
        col_counted = 0
        for square in self.squares:
            while self.squares[square][0] == horizontal_step and row_counted <= self.width:
                if self.squares[square][2] not in symbols_in_row:
                    symbols_in_row.append(self.squares[square][2])
                row_counted += 1
                print(f"key: {square} -- value: {self.squares[square][2]} -- width: {self.width} -- counted: {row_counted} -- row: {symbols_in_row} -- hstep: {horizontal_step}")
                if row_counted == self.width:
                    while row_counted == self.width:
                        if len(symbols_in_row) == 1 and "!!" not in symbols_in_row:
                            print(f"!!!!! :: WIN? :: {symbols_in_row}")
                            sys.exit(0)
                        else:
                            row_counted = 0
                            horizontal_step = 0
                            symbols_in_row = []
                horizontal_step += 1
        for square in self.squares:
            while self.squares[square][1] == vertical_step and col_counted <= self.height:
                if self.squares[square][2] not in symbols_in_col:
                    symbols_in_col.append(self.squares[square][2])
                col_counted += 1
                print(f"key: {square} -- value: {self.squares[square][2]} -- height: {self.height} -- counted: {col_counted} -- row: {symbols_in_col} -- vstep: {vertical_step}")
                if col_counted == self.height:
                    while col_counted == self.height:
                        if len(symbols_in_col) == 1 and "!!" not in symbols_in_col:
                            print(f"!!!!! :: WIN? :: {symbols_in_col}")
                            sys.exit(0)
                        else:
                            col_counted = 0
                            vertical_step = 0
                            symbols_in_col = []
                vertical_step += 1
        return

class piece:
    def __init__(self, symbol, user):
        self.symbol = symbol
        self.user = user

    def play(self, board):
        global last_move
        if self.user == True:
            y, x = input("ROW: \n"), input("COLUMN: \n")
            if f"({x}, {y})" in board.occupied:
                while f"({x}, {y})" in board.occupied:
                    print("Occupied space! Try again. \n")
                    y, x = input("ROW: \n"), input("COLUMN: \n")
            if f"({x}, {y})" not in board.occupied:
                board.squares[f"({x}, {y})"][2] = self.symbol
                board.occupied.append(f"({x}, {y})")
                board.draw()
                board.column_check()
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
                board.column_check()
                last_move = f"({x}, {y})"

def main():
    global turn_count
    tictactoe = board(3, 3)
    mode = input("=============\nWelcome to tic-tac-toe!\n=============\nWould you like to play with [1] or [2] player(s)?\n")
    while mode != "1" and mode != "2":
        mode = input("Please specify either [1] or [2]\n")
    if mode == "1":
        print("You will be X, and the CPU will be O. X plays first!\n")
        x = piece("X", True)
        o = piece("O", False)
    if mode == "2":
        print("Starting two-player mode. X plays first!\n")
        x = piece("X", True)
        o = piece("O", True)
    tictactoe.get_squares()
    tictactoe.draw()
    print("=============")
    while turn_count <= (tictactoe.height * tictactoe.width):
        if turn_count % 2 != 0:
            x.play(tictactoe)
            turn_count += 1
        else:
            o.play(tictactoe)
            turn_count += 1
    sys.exit(0)

main()
