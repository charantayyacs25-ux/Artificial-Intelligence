# Reference: https://github.com/rakshithardy/AI
def display_board(board):
    print()
    for i in range(0,9,3):
        print(' | '.join(board[i:i+3]))
        if i<6: print('---+---+---')
def check_winner(board, player):
    return any(all(board[i]==player for i in line) for line in [(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)])
def board_full(board):
    return all(position != ' ' for position in board)
def play_game():
    board=[' ']*9
    current_player='X'
    print('TIC-TAC-TOE')
    while True:
        display_board(board)
        try:
            position=int(input(f'Player {current_player}, enter position (1-9): '))
            if not 1<=position<=9 or board[position-1]!=' ':
                print('Invalid position. Try again.')
                continue
            board[position-1]=current_player
            if check_winner(board,current_player):
                display_board(board)
                print(f'Player {current_player} wins!')
                break
            if board_full(board):
                display_board(board)
                print("It's a draw!")
                break
            current_player='O' if current_player=='X' else 'X'
        except ValueError:
            print('Please enter a valid number.')
play_game()
