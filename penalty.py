"""90th-Minute Penalty: a beginner-friendly terminal game."""

import random


def play():
    directions = ["left", "center", "right"]
    goals = 0

    print("\n90th-Minute Penalty")
    print("You have five shots. Score at least three to win.")
    print("Type left, center, right, or quit.")

    for shot in range(1, 6):
        while True:
            aim = input(f"\nShot {shot}/5. Where do you aim? ").strip().lower()
            if aim == "quit":
                return
            if aim in directions:
                break
            print("Choose left, center, or right.")

        dive = random.choice(directions)
        if aim == dive:
            print(f"Saved! The keeper went {dive}.")
        else:
            goals += 1
            print(f"GOAL! The keeper went {dive}.")

        print(f"Goals: {goals}/{shot}")

    print(f"\nFinal score: {goals}/5")
    if goals >= 3:
        print("You win the shootout!")
    else:
        print("The keeper wins this time.")


if __name__ == "__main__":
    try:
        play()
    except (EOFError, KeyboardInterrupt):
        print("\nGame ended.")
