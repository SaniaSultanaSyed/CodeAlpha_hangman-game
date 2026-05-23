import random

words = ["sania", "keerthi", "ashwini", "sumi", "likitha"]

secret_word = random.choice(words)

display = ["_"] * len(secret_word)
attempts = 6
guessed_letters = []

hangman = [
'''
 -----
 |   |
 |
 |
 |
 |
---------
''',
'''
 -----
 |   |
 |   O
 |
 |
 |
---------
''',
'''
 -----
 |   |
 |   O
 |   |
 |
 |
---------
''',
'''
 -----
 |   |
 |   O
 |  /|
 |
 |
---------
''',
'''
 -----
 |   |
 |   O
 |  /|\\
 |
 |
---------
''',
'''
 -----
 |   |
 |   O
 |  /|\\
 |  /
 |
---------
''',
'''
 -----
 |   |
 |   O
 |  /|\\
 |  / \\
 |
---------
'''
]

print("🎮 Welcome to Hangman Game 🎮")
print("Guess the hidden word")
print("-"*35)

while attempts > 0:

    print(hangman[6-attempts])
    print("\nWord:", " ".join(display))
    print("❤️ Attempts left:", attempts)
    print("📌 Guessed letters:", guessed_letters)

    guess = input("\nEnter a letter: ").lower()

    if guess in guessed_letters:
        print("⚠️ Already guessed")
        continue

    guessed_letters.append(guess)

    if guess in secret_word:
        print("✅ Correct!")

        for i in range(len(secret_word)):
            if secret_word[i] == guess:
                display[i] = guess

    else:
        attempts -= 1
        print("❌ Wrong Guess!")

    if "_" not in display:
        print("\n🎉 Congratulations! You Won 🎉")
        print("Word was:", secret_word)
        break

if attempts == 0:
    print(hangman[6])
    print("\n💀 Game Over")
    print("Correct word:", secret_word)