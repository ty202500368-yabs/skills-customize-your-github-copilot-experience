# Starter Code: Hangman Game

import random

# Task 1: Set up the game state
words = ['python', 'hangman', 'challenge', 'programming', 'computer']

# TODO: Randomly select a secret word from the list.
secret_word = ""

# TODO: Initialize a set to store guessed letters.
guessed_letters = set()

# TODO: Initialize the number of incorrect guesses and the maximum.
incorrect_guesses = 0
max_incorrect = 6


def display_progress():
    # TODO: Return the secret word with unguessed letters replaced by underscores.
    pass


# Task 2: Build the guessing loop
while incorrect_guesses < max_incorrect:
    # TODO: Display progress and remaining guesses.

    # TODO: Ask the player for a letter and normalize it.
    guess = ""

    # TODO: Validate the guess.

    # TODO: Check whether the guess is new and update game state.

    # TODO: Stop the loop when every letter in the secret word has been guessed.
    break

# Task 3: Finish the game
# TODO: Print a win or lose message based on the final game state.
