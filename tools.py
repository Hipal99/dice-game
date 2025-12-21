import time
import random
import sys


def rollimation():
    print("Rolling", end="")
    for _ in range(4):
        print(".", end="", flush=True)
        time.sleep(0.2)
    print("\n")

def dice_roll(name, sides, rolls):
    

    for i in range(rolls):
        
        temp_num = random.randint(1, sides)

        sys.stdout.write(f"\r{name} is rolling: {temp_num} ")
        sys.stdout.flush()

        time.sleep(0.05 + (i * 0.02))

    final_result = random.randint(1, sides)
    print(f"\r{name} rolled a: {final_result}                  \n")
    return final_result




