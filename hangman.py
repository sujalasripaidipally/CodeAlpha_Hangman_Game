
import random

words = ["python", "apple", "computer", "coding", "student"]

secret_word = random.choice(words)

print("===== WELCOME TO HANGMAN =====")
print("The word contains", len(secret_word), "letters.")

guessed_letters = []
attempts = 6

display_word = "_ " * len(secret_word)

while "_" in display_word and attempts > 0:

    print("\nRemaining attempts:", attempts)

    guess = input("Guess a letter: ").lower()
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter only one alphabet!")
        continue

    if guess in guessed_letters:
        print("You already guessed that letter!")
        continue

    guessed_letters.append(guess)

    if guess in secret_word:
        print("Correct guess!")
    else:
        print("Wrong guess!")
        attempts -= 1

    display_word = ""

    for letter in secret_word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("Hidden word:", display_word)

if "_" not in display_word:
    print("\nCongratulations! You won!")
else:
    print("\nGame over! You lost!")
    print("The correct word was:", secret_word)
