import random

print("🎯 WELCOME TO THE GUESSING GAME 🎯")
print("I'm thinking of a number between 1 and 100...")
print("Try to guess it! 😎\n")

# Generate random number
secret = random.randint(1, 100)
attempts = 0

while True:
    try:
        guess = int(input("👉 Enter your guess: "))
        attempts += 1
    except ValueError:
        print("❌ Please enter a valid number!")
        continue

    # Check guess
    if guess < secret:
        print("📉 Too Low! Try a higher number.\n")
    elif guess > secret:
        print("📈 Too High! Try a lower number.\n")
    else:
        print("🎉 Correct! You guessed the number!")
        print(f"🏆 Total Attempts: {attempts}")
        print("🔥 You Win! 🎊")
        break
