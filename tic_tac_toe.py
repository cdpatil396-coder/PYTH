# Tic Tac Toe Game in Python

board = [" " for _ in range(9)]

def show_board():
    print()
    print(board[0], "|", board[1], "|", board[2])
    print("--+---+--")
    print(board[3], "|", board[4], "|", board[5])
    print("--+---+--")
    print(board[6], "|", board[7], "|", board[8])
    print()

def check_win(player):
    win_conditions = [
        (0,1,2),(3,4,5),(6,7,8),  # rows
        (0,3,6),(1,4,7),(2,5,8),  # columns
        (0,4,8),(2,4,6)           # diagonals
    ]
    for a,b,c in win_conditions:
        if board[a] == board[b] == board[c] == player:
            return True
    return False

def check_draw():
    return " " not in board

player = "X"

print("❌⭕ TIC TAC TOE GAME ❌⭕")
print("Positions are from 1 to 9")
show_board()

while True:
    move = int(input(f"Player {player}, enter position (1-9): ")) - 1

    if board[move] != " ":
        print("Position already taken! Try again.")
        continue

    board[move] = player
    show_board()

    if check_win(player):
        print(f"🎉 Player {player} wins!")
        break

    if check_draw():
        print("🤝 Game Draw!")
        break

    player = "O" if player == "X" else "X"
