import os
import random


def load_rating(player_name, filename="rating.txt"):
    if not os.path.exists(filename):
        return 0

    with open(filename, "r", encoding="utf-8") as file:
        for line in file:
            parts = line.strip().split()
            if len(parts) == 2 and parts[0] == player_name:
                return int(parts[1])
    return 0


def get_options():
    raw_options = input().strip()
    if not raw_options:
        return ["rock", "paper", "scissors"]
    return [opt.strip() for opt in raw_options.split(",") if opt.strip()]


def determine_winner(user_choice, computer_choice, options):
    if user_choice == computer_choice:
        return "draw"

    idx = options.index(user_choice)
    # Формируем список всех остальных элементов: сначала идущие после выбора, затем до него
    reordered = options[idx + 1:] + options[:idx]
    half = len(reordered) // 2

    # Первая половина побеждает выбор пользователя, вторая половина — проигрывает ему
    stronger_options = reordered[:half]

    if computer_choice in stronger_options:
        return "lose"
    return "win"


def main():
    name = input("Enter your name: ")
    print(f"Hello, {name}")

    score = load_rating(name)
    options = get_options()
    print("Okay, let's start")

    while True:
        user_input = input()

        if user_input == "!exit":
            print("Bye!")
            break
        elif user_input == "!rating":
            print(f"Your rating: {score}")
        elif user_input in options:
            computer_choice = random.choice(options)
            outcome = determine_winner(user_input, computer_choice, options)

            if outcome == "draw":
                print(f"There is a draw ({computer_choice})")
                score += 50
            elif outcome == "win":
                print(f"Well done. The computer chose {computer_choice} and failed")
                score += 100
            else:
                print(f"Sorry, but the computer chose {computer_choice}")
        else:
            print("Invalid input")


if __name__ == "__main__":
    main()