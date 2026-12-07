"""LogicVault: a beginner-friendly text-based escape room game."""

import os
import time
from datetime import datetime

from player import Player
from rooms import (
    get_answer,
    get_secret_word,
    is_right_triangle,
    room_one_question,
    room_three_question,
    room_two_question,
)


BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CLUES_FILE = os.path.join(BASE_DIR, "clues.txt")
LEADERBOARD_FILE = os.path.join(BASE_DIR, "leaderboard.txt")
LINE = "=" * 44


def heading(title):
    print("\n" + LINE)
    print(title.center(44))
    print(LINE)


def wrong_answer(player):
    player.add_penalty()
    print("Incorrect or invalid answer. A 10-second penalty was added.")


def play_prime_door(player):
    heading("ROOM 1 - PRIME DOOR")
    number, answer = room_one_question()
    while True:
        entry = get_answer(f"Enter the next prime number after {number}: ")
        if entry is None:
            return False
        try:
            if int(entry) == answer:
                print("Correct! The Prime Door opens.")
                return True
        except ValueError:
            pass
        wrong_answer(player)


def play_fibonacci_lock(player):
    heading("ROOM 2 - FIBONACCI LOCK")
    shown, answer = room_two_question()
    sequence_text = ", ".join(str(number) for number in shown) + ", ?"
    print("Sequence:", sequence_text)
    while True:
        entry = get_answer("Enter the missing next number: ")
        if entry is None:
            return False
        try:
            if int(entry) == answer:
                print("Correct! The Fibonacci Lock opens.")
                return True
        except ValueError:
            pass
        wrong_answer(player)


def play_triangle_gate(player):
    heading("ROOM 3 - TRIANGLE GATE")
    choices = room_three_question()
    letters = ["A", "B", "C"]
    for letter, sides in zip(letters, choices):
        print(f"{letter}. {sides}")

    while True:
        entry = get_answer("Which option is a right-angled triangle? ")
        if entry is None:
            return False
        letter = entry.upper()
        if letter in letters and is_right_triangle(choices[letters.index(letter)]):
            print("Correct! The Triangle Gate opens.")
            return True
        wrong_answer(player)


def play_secret_file(player):
    heading("ROOM 4 - SECRET FILE")
    words, answer = get_secret_word(CLUES_FILE)
    if words is None:
        print("Error: clues.txt is missing. This room cannot be opened.")
        return False
    if answer is None:
        print("Error: clues.txt must contain exactly one word that appears three times.")
        return False

    print("Words in the secret file:")
    print(", ".join(words))
    while True:
        entry = get_answer("Which word appears exactly three times? ")
        if entry is None:
            return False
        if entry.lower() == answer:
            print("Correct! The Secret File is unlocked.")
            return True
        wrong_answer(player)


def save_score(player):
    """Append a completed score to the leaderboard file."""
    date = datetime.now().strftime("%Y-%m-%d")
    with open(LEADERBOARD_FILE, "a", encoding="utf-8") as file:
        file.write(f"{player.name}|{player.escape_time:.2f}|{date}\n")


def read_scores():
    """Read valid saved scores and sort them by final escape time."""
    scores = []
    try:
        with open(LEADERBOARD_FILE, "r", encoding="utf-8") as file:
            for line in file:
                parts = line.strip().split("|")
                if len(parts) == 3:
                    try:
                        scores.append((parts[0], float(parts[1]), parts[2]))
                    except ValueError:
                        continue
    except FileNotFoundError:
        pass
    return sorted(scores, key=lambda score: score[1])


def view_leaderboard():
    heading("TOP 5 LEADERBOARD")
    scores = read_scores()
    if not scores:
        print("No completed escapes have been recorded yet.")
        return
    print(f"{'Rank':<6}{'Player':<18}{'Time':<10}Date")
    for rank, (name, score, date) in enumerate(scores[:5], start=1):
        print(f"{rank:<6}{name:<18}{score:>6.2f}s   {date}")


def start_game():
    heading("ENTER LOGICVAULT")
    name = input("Enter your name (or type quit): ").strip()
    if not name or name.lower() == "quit":
        print("Game cancelled.")
        return

    player = Player(name)
    start_time = time.time()  # Timer starts immediately after receiving the name.
    rooms = [play_prime_door, play_fibonacci_lock, play_triangle_gate, play_secret_file]
    for room in rooms:
        if not room(player):
            print("You left LogicVault. Your score was not saved.")
            return

    actual_time = time.time() - start_time
    player.calculate_escape_time(actual_time)
    save_score(player)
    heading("CONGRATULATIONS! YOU ESCAPED!")
    print(f"Player Name:       {player.name}")
    print(f"Actual Time:       {actual_time:.2f} seconds")
    print(f"Penalty:           {player.penalties} seconds")
    print(f"Final Escape Time: {player.escape_time:.2f} seconds")
    print("Your score has been saved to the leaderboard.")


def main():
    """Display the main menu until the player exits."""
    while True:
        heading("LOGICVAULT - RAJDEEPSINH")
        print("1. Start Game")
        print("2. View Leaderboard")
        print("3. Exit")
        choice = input("Choose an option: ").strip()
        if choice == "1":
            start_game()
        elif choice == "2":
            view_leaderboard()
        elif choice == "3":
            print("Thank you for playing LogicVault. Goodbye!")
            break
        else:
            print("Please enter 1, 2, or 3.")


if __name__ == "__main__":
    main()
