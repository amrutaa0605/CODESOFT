import math

# Game board
board = [' '] * 9


def show_board():
    print("\n")
    print(f" {board[0]} | {board[1]} | {board[2]} ")
    print("---|---|---")
    print(f" {board[3]} | {board[4]} | {board[5]} ")
    print("---|---|---")
    print(f" {board[6]} | {board[7]} | {board[8]} ")
    print("\n")


def show_positions():
    print("\nPositions:")
    print(" 1 | 2 | 3 ")
    print("---|---|---")
    print(" 4 | 5 | 6 ")
    print("---|---|---")
    print(" 7 | 8 | 9 \n")


def check_win(player):
    wins = [
        [0,1,2], [3,4,5], [6,7,8],
        [0,3,6], [1,4,7], [2,5,8],
        [0,4,8], [2,4,6]
    ]

    for win in wins:
        if board[win[0]] == board[win[1]] == board[win[2]] == player:
            return True
    return False


def board_full():
    return ' ' not in board


def empty_spots():
    return [i for i in range(9) if board[i] == ' ']


# Minimax Algorithm with Alpha-Beta Pruning
def minimax(depth, maximizing, alpha, beta):
    if check_win('O'):
        return 10 - depth
    if check_win('X'):
        return depth - 10
    if board_full():
        return 0

    if maximizing:
        best = -math.inf
        for spot in empty_spots():
            board[spot] = 'O'
            score = minimax(depth + 1, False, alpha, beta)
            board[spot] = ' '
            best = max(best, score)
            alpha = max(alpha, score)
            if beta <= alpha:
                break
        return best
    else:
        best = math.inf
        for spot in empty_spots():
            board[spot] = 'X'
            score = minimax(depth + 1, True, alpha, beta)
            board[spot] = ' '
            best = min(best, score)
            beta = min(beta, score)
            if beta <= alpha:
                break
        return best


def ai_move():
    best_score = -math.inf
    best_spot = 0

    for spot in empty_spots():
        board[spot] = 'O'
        score = minimax(0, False, -math.inf, math.inf)
        board[spot] = ' '

        if score > best_score:
            best_score = score
            best_spot = spot

    return best_spot


def play():
    global board
    board = [' '] * 9

    print("\n========== TIC TAC TOE ==========")
    print("You're X, I'm O. Let's play!")
    show_positions()

    while True:
        show_board()

        # Player move
        while True:
            try:
                move = int(input("Your move (1-9): ")) - 1
                if move < 0 or move > 8:
                    print("Pick a number between 1 and 9!")
                    continue
                if board[move] != ' ':
                    print("That spot's taken!")
                    continue
                break
            except ValueError:
                print("Type a valid number!")

        board[move] = 'X'

        if check_win('X'):
            show_board()
            print("You win! 🎉")
            break

        if board_full():
            show_board()
            print("It's a tie!")
            break

        # AI move
        print("\nThinking...")
        ai_spot = ai_move()
        board[ai_spot] = 'O'
        print(f"I pick spot {ai_spot + 1}")

        if check_win('O'):
            show_board()
            print("I win! 🤖")
            break

        if board_full():
            show_board()
            print("It's a tie!")
            break


# Start the game
if __name__ == "__main__":
    while True:
        play()
        again = input("\nPlay again? (y/n): ")
        if again.lower() != 'y':
            print("Thanks for playing!")
            break