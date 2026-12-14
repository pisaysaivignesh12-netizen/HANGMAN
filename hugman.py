
import random
words = ["apple", "tiger", "python", "mango", "school"]
word = random.choice(words)
guessed_letters = []
wrong_guesses = 0
max_attempts = 6

print("**********************************")
print("       WELCOME TO HANGMAN GAME!!")
print("**********************************")
while wrong_guesses < max_attempts:
    display = ""
for letter in word:
        if letter in guessed_letters:
            display += letter + " "
        else:
            display += "_ "

    print("\nWord:", display)
    if all(letter in guessed_letters for letter in word):
        print("Congratulations! You won!")
        break

    guess = input("Guess a letter: ").lower()
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter a single letter.")
        continue
    if guess in guessed_letters:
        print("You already guessed that letter!")
        continue
guessed_letters.append(guess)
    if guess in word:
        print("Correct guess!")
    else:
        wrong_guesses += 1
        print("Wrong guess!")
        print("Attempts left:", max_attempts - wrong_guesses)

else:
    print("\nGame Over!")
    print("The correct word was:", word)
