import random

moves = ['rock', 'paper', 'scissors']

def get_winner(player, ai):
    if player == ai:
        return 0
    elif (player == 'rock' and ai == 'scissors') or \
         (player == 'paper' and ai == 'rock') or \
         (player == 'scissors' and ai == 'paper'):
        return -1  # human win
    else:
        return 1  # AI win

def minimax(player_move):
    scores = {}
    for ai_move in moves:
        scores[ai_move] = get_winner(player_move, ai_move)
    best_move = max(scores, key=scores.get)
    return best_move, scores[best_move]

def play():
    print("=== Rock Paper Scissors AI ===")
    while True:
        player = input("Enter your move (rock/paper/scissors or 'quit'): ").lower()
        if player == 'quit':
            print("Game ended.")
            break
        if player not in moves:
            print("Invalid move! Try again.")
            continue

        ai_move, score = minimax(player)
        print(f"AI chose: {ai_move}")

        if score == 1:
            print("AI wins this round!")
        elif score == 0:
            print("It's a draw!")
        else:
            print("You win this round!")

        print("-" * 30)

play()