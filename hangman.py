import random

words = ["python", "apple", "computer", "college", "flower"]

secret_word = random.choice(words)

guessed_letters = []

attempts = 6

print("================================")
print(" WELCOME TO HANGMAN")
print("================================")

while attempts > 0:

    display_word = ""

    for letter in secret_word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("\nWord:", display_word)
    print("Attempts remaining:", attempts)

    if all(letter in guessed_letters for letter in secret_word):
        print("\nCongratulations! You guessed the word!")
        break

    guess = input("Guess a letter: ").lower()

    if len(guess) != 1 or not guess.isalpha():
        print("Please enter only one alphabet.")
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

else:
    print("\nGame Over!")
    print("The correct word was:", secret_word)

print("\nThank you for playing!")
