
import random

# List of 5 words
words = ["apple", "tiger", "python", "mango", "school"]

# Select a random word
word = random.choice(words)

guessed_letters = []
wrong_guesses = 0
max_attempts = 6

print("**********************************")
print("       WELCOME TO HANGMAN GAME!!")
print("**********************************")

while wrong_guesses < max_attempts:

    # Display the word
    display = ""

    for letter in word:
        if letter in guessed_letters:
            display += letter + " "
        else:
            display += "_ "

    print("\nWord:", display)

    # Check whether the player won
    if all(letter in guessed_letters for letter in word):
        print("Congratulations! You won!")
        break

    guess = input("Guess a letter: ").lower()

    # Validate input
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter a single letter.")
        continue

    # Prevent repeated guesses
    if guess in guessed_letters:
        print("You already guessed that letter!")
        continue

    guessed_letters.append(guess)

    # Check the guessed letter
    if guess in word:
        print("Correct guess!")
    else:
        wrong_guesses += 1
        print("Wrong guess!")
        print("Attempts left:", max_attempts - wrong_guesses)

else:
    print("\nGame Over!")
    print("The correct word was:", word)
