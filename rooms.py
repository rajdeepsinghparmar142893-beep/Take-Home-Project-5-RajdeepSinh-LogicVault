"""Challenge functions for the four LogicVault rooms."""

import random
import re


QUIT_WORD = "quit"


def is_prime(number):
    """Return True when number is a prime number."""
    if number < 2:
        return False
    for divisor in range(2, int(number ** 0.5) + 1):
        if number % divisor == 0:
            return False
    return True


def next_prime(number):
    """Find the first prime number after number."""
    candidate = number + 1
    while not is_prime(candidate):
        candidate += 1
    return candidate


def fibonacci(count):
    """Return a list containing count Fibonacci numbers."""
    sequence = [1, 1]
    while len(sequence) < count:
        sequence.append(sequence[-1] + sequence[-2])
    return sequence[:count]


def is_right_triangle(sides):
    """Check a tuple of three sides using Pythagoras' theorem."""
    a, b, c = sorted(sides)
    return a > 0 and a * a + b * b == c * c


def get_secret_word(clues_path):
    """Read clues and return the one word that occurs exactly three times."""
    try:
        with open(clues_path, "r", encoding="utf-8") as file:
            words = re.findall(r"[A-Za-z]+", file.read().lower())
    except FileNotFoundError:
        return None, None

    counts = {}
    for word in words:
        counts[word] = counts.get(word, 0) + 1

    matches = [word for word, count in counts.items() if count == 3]
    if len(matches) != 1:
        return words, None
    return words, matches[0]


def room_one_question():
    """Create a different valid Prime Door question for each game."""
    number = random.randint(10, 80)
    return number, next_prime(number)


def room_two_question():
    """Create a Fibonacci sequence with its final value hidden."""
    length = random.randint(6, 8)
    sequence = fibonacci(length)
    return sequence[:-1], sequence[-1]


def room_three_question():
    """Return three shuffled choices with exactly one right triangle."""
    right_choices = [(3, 4, 5), (5, 12, 13), (6, 8, 10), (8, 15, 17)]
    wrong_choices = [(2, 3, 4), (5, 5, 5), (4, 6, 7), (7, 8, 9), (3, 5, 6)]
    choices = [random.choice(right_choices)] + random.sample(wrong_choices, 2)
    random.shuffle(choices)
    return choices


def get_answer(prompt):
    """Read an answer and return None when the player wants to quit."""
    answer = input(prompt).strip()
    if answer.lower() == QUIT_WORD:
        return None
    return answer
