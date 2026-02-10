import random

print("🎲 LUDU DICE SIMULATOR 🎲")
input("\nPress 'Enter' to roll...")

while True:

    dice_result = random.randint(1, 6)
    print(f"You rolled: {dice_result}\n")

    if dice_result == 6:
        print("🔥 WOW! You got a Six! Roll again.")

    again = input("\nRoll again? (y/n): ").lower().strip()

    if again == 'n':
        print("Game Over! Thank you.")
        break
    elif again != 'y':
        print("Invalid input! But I'm assuming you want to play again...")
