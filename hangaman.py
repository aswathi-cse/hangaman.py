"""Word Vault: a small, text-based word guessing game."""

import random


WORDS = ["array", "queue", "stack", "debug", "print"]
MAX_MISSES = 6


def play_game():
    secret_word = random.choice(WORDS)
    guessed_letters = []
    incorrect_guesses = 0

    print("=" * 38)
    print("          WORD VAULT")
    print("=" * 38)
    print("Unlock the hidden technical word, one letter at a time.")
    print(f"You can make {MAX_MISSES} incorrect guesses. Good luck!\n")

    while incorrect_guesses < MAX_MISSES:
        progress = " ".join(
            letter if letter in guessed_letters else "_"
            for letter in secret_word
        )
        print(f"Word: {progress}")
        print(f"Incorrect guesses left: {MAX_MISSES - incorrect_guesses}")
        if guessed_letters:
            print("Letters tried: " + ", ".join(sorted(guessed_letters)))

        guess = input("Choose one letter: ").strip().lower()

        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single letter from A to Z.\n")
            continue
        if guess in guessed_letters:
            print(f"You already tried '{guess}'. Pick another letter.\n")
            continue

        guessed_letters.append(guess)

        if guess in secret_word:
            print(f"Nice! '{guess}' is in the word.\n")
            if all(letter in guessed_letters for letter in secret_word):
                print(f"You unlocked the word: {secret_word}")
                print("Well played!\n")
                return
        else:
            incorrect_guesses += 1
            print(f"No '{guess}' this time.\n")

    print(f"Vault locked! The word was '{secret_word}'. Better luck next time.\n")


if __name__ == "__main__":
    play_game()
