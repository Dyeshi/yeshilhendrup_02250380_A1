def number_guessing_game():
    """
    Play the Number Guessing Game.
    
    The program picks a random number between 1 and 100.
    The user guesses numbers until they find the correct one.
    Feedback is given whether the guess is too low or too high.
    Attempts are counted and displayed upon success.
    """
    print("Guess a number between 1 and 100...")

    number_to_guess = random.randint(1, 100)
    attempts = 0

    while True:
        try:
            guess = int(input("Guess the number: "))
            if guess < 1 or guess > 100:
                print("Please enter a number between 1 and 100.")
                continue
            attempts += 1
            if guess < number_to_guess:
                print("Too low! Try again.")
            elif guess > number_to_guess:
                print("Too high! Try again.")
            else:
                print(f"Correct! You guessed the number in {attempts} attempts.\n")
                break
        except ValueError:
            print("Invalid input. Please enter an integer.")

def rock_paper_scissors_game():
    """
    Play Rock, Paper, Scissors against the computer.
    
    User inputs rock, paper, or scissors.
    The computer randomly chooses.
    The game determines the winner and keeps track of scores.
    The game continues until the user types 'quit'.
    """
    choices = ['rock', 'paper', 'scissors']
    wins = losses = draws = 0

    print("Welcome to Rock, Paper, Scissors!")

    while True:
        user_choice = input("Enter rock, paper, or scissors (or 'quit' to exit): ").lower()
        if user_choice == 'quit':
            print(f"Final results: {wins} Wins, {losses} Losses, {draws} Draws")
            break
        if user_choice not in choices:
            print("Invalid choice. Please enter rock, paper, or scissors.")
            continue

        computer_choice = random.choice(choices)
        print(f"Computer chose: {computer_choice}")

        if user_choice == computer_choice:
            print("It's a draw!\n")
            draws += 1
        elif (
            (user_choice == 'rock' and computer_choice == 'scissors') or
            (user_choice == 'paper' and computer_choice == 'rock') or
            (user_choice == 'scissors' and computer_choice == 'paper')
        ):
            print("Tashi Delek, You win!")
            wins += 1
        else:
            print("Gom ma thary, You lose!")
            losses += 1

def main_menu():
    """
    Display the main menu and handle user game selection.
    
    Users can choose to play either game or exit the program.
    """
    while True:
        print("Select a game (1-3):")
        print("1. Guess Number Game")
        print("2. Rock Paper Scissors Game")
        print("3. Exit program")
        
        choice = input("Enter your choice: ")

        if choice == '1':
            number_guessing_game()
        elif choice == '2':
            rock_paper_scissors_game()
        elif choice == '3':
            print("Thanks for playing! Goodbye.")
            break
        else:
            print("Invalid choice. Please enter 1, 2, or 3.\n")

if __name__ == "__main__":
    main_menu()