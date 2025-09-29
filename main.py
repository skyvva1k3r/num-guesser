import click
import random
import time
from datetime import datetime

class NumberGuessingGame:
    def __init__(self):
        self.high_scores = {
            'easy': {'attempts': float('inf'), 'time': float('inf'), 'player': ''},
            'medium': {'attempts': float('inf'), 'time': float('inf'), 'player': ''},
            'hard': {'attempts': float('inf'), 'time': float('inf'), 'player': ''}
        }
        self.current_player = ""
    
    def display_welcome(self):
        click.clear()
        print("Welcome to the Number Guessing Game!")
        print("=" * 50)
        print("I'm thinking of a number between 1 and 100.")
        print("You'll have limited chances to guess the correct number.")
        print()
    
    def get_difficulty_level(self):
        print("Please select the difficulty level:")
        print("1. Easy (10 chances)")
        print("2. Medium (5 chances)")
        print("3. Hard (3 chances)")
        print("4. Custom (Choose your own chances)")
        
        while True:
            choice = click.prompt("Enter your choice (1-4)", type=int)
            
            if choice == 1:
                return 'easy', 10
            elif choice == 2:
                return 'medium', 5
            elif choice == 3:
                return 'hard', 3
            elif choice == 4:
                chances = click.prompt("Enter number of chances", type=int)
                return 'custom', chances
            else:
                print("Invalid choice! Please enter 1, 2, 3, or 4.")
    
    def get_hint(self, secret_number, guess, attempts_used, total_chances):
        """Provide hints based on the game state"""
        difference = abs(secret_number - guess)
        
        if attempts_used >= total_chances * 0.7:
            if secret_number % 2 == 0:
                print("Hint: The number is even")
            else:
                print("Hint: The number is odd")
            
            if secret_number > 50:
                print("Hint: The number is greater than 50")
            else:
                print("Hint: The number is less than or equal to 50")
        else:
            if difference <= 5:
                print("Hint: You're very close!")
            elif difference <= 15:
                print("Hint: You're getting warmer")
            else:
                print("Hint: You're quite far away")
    
    def play_round(self, difficulty, max_chances):
        secret_number = random.randint(1, 100)
        attempts = 0
        start_time = time.time()
        
        print()
        print(f"Great! You have selected the {difficulty.capitalize()} difficulty level.")
        print(f"You have {max_chances} chances to guess the number.")
        print("Let's start the game!")
        print()
        
        while attempts < max_chances:
            attempts += 1
            chances_left = max_chances - attempts + 1
            
            print(f"Chances left: {chances_left}")
            
            while True:
                try:
                    guess = click.prompt("Enter your guess", type=int)
                    if 1 <= guess <= 100:
                        break
                    else:
                        print("Please enter a number between 1 and 100!")
                except ValueError:
                    print("Please enter a valid number!")
            
            if guess == secret_number:
                end_time = time.time()
                time_taken = end_time - start_time
                
                print()
                print("=" * 50)
                print(f"Congratulations {self.current_player}! You guessed the correct number!")
                print(f"It took you {attempts} attempts and {time_taken:.1f} seconds.")
                print("=" * 50)
                
                self.update_high_score(difficulty, attempts, time_taken)
                return True, attempts, time_taken
            
            else:
                print("Incorrect!", end="")
                if guess < secret_number:
                    print(f" The number is greater than {guess}.")
                else:
                    print(f" The number is less than {guess}.")
                
                if attempts >= 2 and attempts < max_chances:
                    if click.confirm("Would you like a hint?"):
                        self.get_hint(secret_number, guess, attempts, max_chances)
                
                print()
        
        print()
        print("=" * 50)
        print("Game Over! You've run out of chances.")
        print(f"The secret number was {secret_number}.")
        print("=" * 50)
        return False, attempts, time.time() - start_time
    
    def update_high_score(self, difficulty, attempts, time_taken):
        """Update high score if current game is better"""
        current_best = self.high_scores[difficulty]
        
        if (attempts < current_best['attempts'] or 
            (attempts == current_best['attempts'] and time_taken < current_best['time'])):
            
            self.high_scores[difficulty] = {
                'attempts': attempts,
                'time': time_taken,
                'player': self.current_player,
                'date': datetime.now().strftime("%Y-%m-%d %H:%M")
            }
    
    def display_high_scores(self):
        print()
        print("HIGH SCORES")
        print("=" * 40)
        
        for difficulty in ['easy', 'medium', 'hard']:
            score = self.high_scores[difficulty]
            if score['attempts'] != float('inf'):
                print(
                    f"{difficulty.capitalize():<8} - {score['attempts']} attempts, "
                    f"{score['time']:.1f}s by {score['player']} on {score['date']}"
                )
            else:
                print(f"{difficulty.capitalize():<8} - No high score yet")
        
        print("=" * 40)

@click.command()
def main():
    """Number Guessing Game - Guess the secret number between 1 and 100!"""
    game = NumberGuessingGame()
    
    game.current_player = click.prompt("Enter your name", default="Player")
    
    while True:
        game.display_welcome()
        
        if click.confirm("Would you like to see the high scores?"):
            game.display_high_scores()
            print()
        
        difficulty, max_chances = game.get_difficulty_level()
        
        won, attempts, time_taken = game.play_round(difficulty, max_chances)
        
        print()
        if not click.confirm("Would you like to play again?"):
            print("Thanks for playing!")
            
            game.display_high_scores()
            break

if __name__ == '__main__':
    main()