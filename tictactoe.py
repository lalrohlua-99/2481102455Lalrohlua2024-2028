WINS = [(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]


def winner(b):
    for a, c, d in WINS:
        if b[a] != ' ' and b[a] == b[c] == b[d]:
            return b[a]
    return None


def minimax(b, turn, ai, human):
    w = winner(b)
    if w == ai:
        return 1
    if w == human:
        return -1
    if ' ' not in b:
        return 0
    scores = []
    for i in range(9):
        if b[i] == ' ':
            b[i] = turn
            nxt = human if turn == ai else ai
            scores.append(minimax(b, nxt, ai, human))
            b[i] = ' '
    return max(scores) if turn == ai else min(scores)


def best_move(b, ai, human):
    if b.count(' ') == 9:
        return 4                     # empty board: take the centre (saves time)
    best, move = -2, None
    for i in range(9):
        if b[i] == ' ':
            b[i] = ai
            s = minimax(b, human, ai, human)
            b[i] = ' '
            if s > best:
                best, move = s, i
    return move


def show(b):
    print()
    for r in range(3):
        row = [b[r*3 + c] if b[r*3 + c] != ' ' else str(r*3 + c + 1) for c in range(3)]
        print(" " + " | ".join(row))
        if r < 2:
            print("---+---+---")
    print()


def ask_move(board, name):
    while True:
        move = input(f"{name}, your move (1-9): ").strip()
        if move.isdigit() and 1 <= int(move) <= 9 and board[int(move) - 1] == ' ':
            return int(move) - 1
        print("Invalid move, try again.")


def play():
    mode = ""
    while mode not in ("1", "2"):
        mode = input("Choose mode:\n 1) Play vs AI\n 2) Two players (take turns)\n[1/2]: ").strip()

    board = [' '] * 9
    turn = 'X'                                   # X always goes first

    if mode == "1":
        choice = ""
        while choice not in ("X", "O"):
            choice = input("Choose your symbol (X goes first) [X/O]: ").strip().upper()
        human = choice
        ai = 'O' if human == 'X' else 'X'
        names = {human: "You"}
    else:
        human = ai = None
        names = {'X': "Player 1 (X)", 'O': "Player 2 (O)"}

    show(board)
    while winner(board) is None and ' ' in board:
        if mode == "1" and turn == ai:
            print("AI is thinking...")
            board[best_move(board, ai, human)] = ai
        else:
            board[ask_move(board, names[turn])] = turn
        show(board)
        turn = 'O' if turn == 'X' else 'X'

    w = winner(board)
    if w is None:
        print("It's a draw!")
    elif mode == "1":
        print("You win!" if w == human else "AI wins!")
    else:
        print(f"{names[w]} wins!")


while True:
    play()
    if input("Play again? (y/n): ").strip().lower() != 'y':
        break
