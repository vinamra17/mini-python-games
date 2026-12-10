"""Rock Paper Scissors with a Grudge. Run with Python 3."""
import random

MOVES = ["rock", "paper", "scissors"]
# Each key beats its value.
BEATS = {"rock": "scissors", "paper": "rock", "scissors": "paper"}


def computer_move(history):
    """Counter the favorite from the last five moves, most of the time."""
    recent = history[-5:]
    if not recent or random.randint(1, 4) == 1:
        return random.choice(MOVES)

    highest_count = 0
    favorites = []
    for move in MOVES:
        count = recent.count(move)
        if count > highest_count:
            highest_count = count
            favorites = [move]
        elif count == highest_count:
            favorites.append(move)

    predicted = random.choice(favorites)
    for move in MOVES:
        if BEATS[move] == predicted:
            return move


def main():
    print("ROCK PAPER SCISSORS WITH A GRUDGE")
    print("The computer remembers your last five moves. Keep it guessing!")
    print("First to 5 wins. Ties don't count.")

    history = []
    player_score = 0
    computer_score = 0
    shortcuts = {"r": "rock", "p": "paper", "s": "scissors"}

    while player_score < 5 and computer_score < 5:
        player = input("\nRock, paper, or scissors? (r/p/s, q to quit): ").strip().lower()
        if player in ["q", "quit"]:
            print(f"Final score: You {player_score} | Computer {computer_score}.")
            return
        player = shortcuts.get(player, player)
        if player not in MOVES:
            print("Pick rock, paper, or scissors.")
            continue

        # Pick using past rounds, before recording this move.
        computer = computer_move(history)
        history.append(player)
        print(f"You chose {player}. The computer chose {computer}.")

        if player == computer:
            print("Tie.")
        elif BEATS[player] == computer:
            player_score += 1
            print("You win the round!")
        else:
            computer_score += 1
            print("The computer wins the round!")

        print(f"Score: You {player_score} | Computer {computer_score}")

    if player_score == 5:
        print("\nYou win the match. Grudge settled!")
    else:
        print("\nThe computer wins. Try switching up your moves next time.")


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print("\nGame closed.")
