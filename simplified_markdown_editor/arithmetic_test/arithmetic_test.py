import random


LEVEL_DESCRIPTIONS = {
    1: "simple operations with numbers 2-9",
    2: "integral squares of 11-29",
}


def choose_level():
    while True:
        print("Which level do you want? Enter a number:")
        print(f"1 - {LEVEL_DESCRIPTIONS[1]}")
        print(f"2 - {LEVEL_DESCRIPTIONS[2]}")
        user_input = input()

        if user_input in ("1", "2"):
            return int(user_input)
        print("Incorrect format.")


def generate_task(level):
    if level == 1:
        a = random.randint(2, 9)
        b = random.randint(2, 9)
        op = random.choice(["+", "-", "*"])
        question = f"{a} {op} {b}"

        if op == "+":
            answer = a + b
        elif op == "-":
            answer = a - b
        else:
            answer = a * b

        return question, answer

    num = random.randint(11, 29)
    return str(num), num ** 2


def get_user_answer():
    while True:
        user_input = input()
        try:
            return int(user_input)
        except ValueError:
            print("Incorrect format.")


def main():
    level = choose_level()
    score = 0
    total_questions = 5

    for _ in range(total_questions):
        question, correct_answer = generate_task(level)
        print(question)
        user_answer = get_user_answer()

        if user_answer == correct_answer:
            print("Right!")
            score += 1
        else:
            print("Wrong!")

    print(f"Your mark is {score}/{total_questions}. Would you like to save the result? Enter yes or no.")
    save_choice = input()

    if save_choice in ("yes", "YES", "y", "Yes"):
        print("What is your name?")
        name = input()
        result_line = f"{name}: {score}/{total_questions} in level {level} ({LEVEL_DESCRIPTIONS[level]}).\n"

        with open("results.txt", "a", encoding="utf-8") as file:
            file.write(result_line)

        print('The results are saved in "results.txt".')


if __name__ == "__main__":
    main()