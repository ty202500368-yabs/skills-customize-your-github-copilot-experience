# 📘 Assignment: Games in Python

## 🎯 Objective

Build a Hangman word-guessing game using Python strings, loops, conditionals, and user input.

## 📝 Tasks

### 🛠️ Set Up the Game State

#### Description
Prepare the word list, select a secret word, and initialize the variables that track the player's guesses and remaining attempts.

#### Requirements
Completed program should:

- Select a secret word randomly from the provided word list.
- Keep track of every letter the player has guessed.
- Allow the player six incorrect guesses.
- Display the secret word as underscores with correctly guessed letters revealed.

### 🛠️ Build the Guessing Loop

#### Description
Create the main game loop that asks for guesses and updates the game state until the game is finished.

#### Requirements
Completed program should:

- Prompt the player to enter one letter per turn.
- Reject guesses that are not exactly one alphabetic character.
- Do not count a repeated letter as an incorrect guess.
- Update remaining incorrect guesses only when a new guess is not in the secret word.
- Stop the loop when the word is complete or no incorrect guesses remain.

### 🛠️ Finish the Game

#### Description
Display the player's progress after each guess and show a clear result when the game ends.

#### Requirements
Completed program should:

- Show the current progress in `_ _ _` format.
- Show the remaining incorrect guesses after each guess.
- Display a win message with the secret word when the player wins.
- Display a lose message with the secret word when the player runs out of guesses.
