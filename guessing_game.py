import random

def play_guessing_game():
    """
    A simple number guessing game.
    The computer picks a random number between 1 and 100,
    and the player has to guess it.
    """
    
    # Computer picks a random number
    secret_number = random.randint(1, 100)
    attempts = 0
    max_attempts = 10
    guessed = False
    
    print("=" * 50)
    print("🎮 WELCOME TO THE NUMBER GUESSING GAME! 🎮")
    print("=" * 50)
    print(f"\nI'm thinking of a number between 1 and 100.")
    print(f"You have {max_attempts} attempts to guess it!\n")
    
    while attempts < max_attempts and not guessed:
        try:
            # Get player's guess
            guess = int(input(f"Attempt {attempts + 1}/{max_attempts} - Enter your guess: "))
            
            # Check if guess is in valid range
            if guess < 1 or guess > 100:
                print("❌ Please enter a number between 1 and 100!\n")
                continue
            
            attempts += 1
            
            # Compare guess with secret number
            if guess == secret_number:
                guessed = True
                print(f"\n🎉 CONGRATULATIONS! You guessed it in {attempts} attempts!")
                print(f"The number was: {secret_number}\n")
                
            elif guess < secret_number:
                print(f"📈 Too low! Try a higher number.\n")
                
            else:  # guess > secret_number
                print(f"📉 Too high! Try a lower number.\n")
        
        except ValueError:
            print("❌ Invalid input! Please enter a valid number.\n")
    
    # Game over
    if not guessed:
        print(f"\n💔 Game Over! You didn't guess the number in {max_attempts} attempts.")
        print(f"The secret number was: {secret_number}\n")

def main():
    """Main function to run the game."""
    play_again = True
    
    while play_again:
        play_guessing_game()
        
        # Ask if player wants to play again
        response = input("Do you want to play again? (yes/no): ").lower().strip()
        play_again = response in ['yes', 'y']
        
        if play_again:
            print("\n" + "=" * 50 + "\n")

if __name__ == "__main__":
    main()
