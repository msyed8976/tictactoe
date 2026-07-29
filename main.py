import sys, random
from gametrack import TURN_COUNT
from board import *
from piece import *

def main():
    global TURN_COUNT

    print("=======================\nWelcome to tic-tac-toe!\n=======================")

    grid = None

    custom_grid = input("Would you like to play with a custom grid size? Please specify [y] or [n]:\n")

    while custom_grid != "y" and custom_grid != "n":
        custom_grid = input("Invalid input! Please specify [y] or [n]:\n")

    if custom_grid == "y":
        while grid == None:
            try:
                grid = int(input("Please specify an [odd number]:\n"))
            except ValueError:
                print("Inavlid input. Enter an integer!")

        while grid % 2 == 0:
            grid = int(input("Please specify an [ODD number]:\n"))

    if custom_grid == "n":
        grid = 3

    tictactoe = board(grid, grid)

    mode = input("Would you like to play with [1] or [2] player(s)?\n")

    while mode != "1" and mode != "2":
        mode = input("Please specify either [1] or [2]:\n")

    if mode == "1":
        print("\n>>> You will be X, and the CPU will be O. You play first! <<<")
        x = piece("X", True)
        o = piece("O", False)

    if mode == "2":
        print("\n>>> Starting two-player mode. X plays first! <<<")
        x = piece("X", True)
        o = piece("O", True)

    tictactoe.get_squares()
    tictactoe.draw()

    while TURN_COUNT <= (tictactoe.height * tictactoe.width):
        print(f"Current TURN: {TURN_COUNT}")
        if TURN_COUNT % 2 != 0:
            print(f"Current PLAYER: [X]")
            x.play(tictactoe)
            TURN_COUNT += 1
        else:
            print(f"Current PLAYER: [O]")
            o.play(tictactoe)
            TURN_COUNT += 1

    print(f">>> GAME DRAW! Bummer! <<<")

    sys.exit(0)

main()
