import random
import rolling as rolla
from asci import game_art

player_score = 0
cpu_score = 0
turns = 10
print(game_art)
while turns > 0:
    roll = input("Do you want to roll the dice? ").upper()

    if roll == "YES":
        rolla.rollimation()
        dice_player = random.randint(1, 6)
        dice_cpu = random.randint(1, 6)
        print(f"You rolled {dice_player}\n")
        print(f"CPU rolled {dice_cpu}\n")
        print("=" * 30)
        player_score += dice_player
        cpu_score += dice_cpu
        turns -= 1
        print(f"Your score is {player_score}\n")
        print(f"CPU score is {cpu_score}\n")
        print("=" * 30)
        print(f"there are {turns} turns left\n")
    
    elif roll == "NO":
        print(f"Your score was {player_score}")
        print(f"CPU score was {cpu_score}")
        print("cya")

        break

    else:
        print("Please type either yes or no")

if player_score > cpu_score:
    print(f"You win with a score of {player_score}")
elif cpu_score > player_score:
    print(f"You lose with a score of {player_score}")
else:
    print(f"Its a tie, {player_score} to {cpu_score}")