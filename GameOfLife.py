import random

def buildBoardRandom(row, col):
    board = [[0 for i in range(col)] for _ in range(row)]
    for i in range(row):
        for j in range(col):
            ran = random.randint(0, 1)
            board[i][j] = ran
    return board

def buildBoardUser(row, col):
    board = [[0 for i in range(col)] for _ in range(row)]
    print(f"Enter what positions on the board you want to be set as alive, Enter '-1' for either of the coordinates to end the loop and create your board")
    x = int(input(f"Enter the x coordinate - (0-{col}): "))
    y = int(input(f"Enter the y coordinate - (0-{row}): "))
    while x >= 0 and y >= 0:
        board[x - 1][y - 1] = 1
        printBoard(board, row, col)
        x = int(input(f"Enter the x coordinate- (0-{col}): "))
        y = int(input(f"Enter the y coordinate- (0-{row}): "))
    return board

def printBoard(board, row, col):
    for i in range(row):
        for j in range(col):
            print(board[i][j], end="")
        print()
def copyBoard(board, row, col):
    newBoard = [[0 for i in range(col)] for _ in range(row)]
    for i in range(row):
        for j in range(col):
            newBoard[i][j] = board[i][j]
    return newBoard

def change(old, new, row, col):
    for i in range(row):
        for j in range(col):
            if old[i][j] != new[i][j]:
                return 0
    return 1

def count(board, row, col):
    alive = 0
    for i in range(row):
        for j in range(col):
            if board[i][j] == 1:
                alive += 1
    return alive

def neigh(board, row, col, i, j):
    alive = 0
    posAround = [
        (j-1, i-1),(j, i - 1),(j+1, i-1),
        (j-1, i)      ,(j+1,i),
        (j-1, i+1),(j, i+1),(j+1, i+1)
        ]
    for i in range(8):
        if 0 <= posAround[i][0] < row and 0 <= posAround[i][1] < col:
            if board[posAround[i][0]][posAround[i][1]] == 1:
                alive += 1
    return alive

def all_neigh(board, row, col):
    pass

def main():
    board = buildBoardRandom(5, 5)
    printBoard(board, 5, 5)
    print(neigh(board, 5, 5, 2, 2))
main()
