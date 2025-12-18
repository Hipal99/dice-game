import time

def rollimation():
    print("Rolling", end="")
    for _ in range(4):
        print(".", end="", flush=True)
        time.sleep(0.2)
    print("\n")
