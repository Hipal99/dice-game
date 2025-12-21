import random
import tools
from asci import game_art

player_score = 0
cpu_score = 0
turns = 10
print(game_art)

player_name = input("What is you name? ")

while turns > 0:
    print(f"\n--- TURN {11 - turns} ---")
    roll = input("Do you want to roll the dice? ").upper()
    print("\n")
    if roll == "YES" or roll == "Y":
        tools.rollimation()
        dice_player = tools.dice_roll(player_name, 6, 10)
        dice_cpu = tools.dice_roll("CPU", 6, 10)
        print("=" * 30)
        player_score += dice_player
        cpu_score += dice_cpu
        turns -= 1
        print(f"Your score is {player_score}\n")
        print(f"CPU score is {cpu_score}\n")
        print("=" * 30)
        print(f"there are {turns} turns left\n")
    
    elif roll == "NO" or roll == "N":
        print(f"Your score was {player_score}")
        print(f"CPU score was {cpu_score}")
        print("cya")

        break

    else:
        print("Please type either yes or no")

if player_score > cpu_score:
    print(f"{player_name} wins with a score of {player_score} against CPU with a score of {cpu_score}")
elif cpu_score > player_score:
    print(f"{player_name} loses with a score of {player_score} against CPU with a score of {cpu_score}")
else:
    print(f"Its a tie, {player_score} to {cpu_score}")