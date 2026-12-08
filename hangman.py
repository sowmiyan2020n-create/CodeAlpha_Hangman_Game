import random

# List of 5 words
words = ["apple", "tiger", "school", "python", "flower"]

# Select a random word
word = random.choice(words)

guessed = []
attempts = 6

print("===== HANGMAN GAME =====")
print("Guess the hidden word!")

while attempts > 0:

    display = ""

    for letter in word:
        if letter in guessed:
            display += letter + " "
        else:
            display += "_ "

    print("\nWord:", display)
    print("Attempts left:", attempts)

    guess = input("Enter a letter: ").lower()

    if len(guess) != 1 or not guess.isalpha():
        print("Please enter only one letter!")
        continue

    if guess in guessed:
        print("You already guessed this letter!")
        continue

    guessed.append(guess)

    if guess in word:
        print("Correct guess!")
    else:
        attempts -= 1
        print("Wrong guess!")

    if all(letter in guessed for letter in word):
        print("\nCongratulations! You won!")
        break

if attempts == 0:
    print("\nGame Over!")
    print("The correct word was:", word)
