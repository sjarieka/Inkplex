import time
import random

def start_game():
    print("--- WELKOM BIJ INKPLEX ---")
    tijd, batterij = 22, 100
    while tijd < 6 and batterij > 0:
        print(f"TIJD: {tijd}:00 | BATTERIJ: {batterij}%")
        input("Actie? (1-5 voor camera's): ")
        tijd += 1
        batterij -= 10
    if batterij <= 0:
        print("GEEN STROOM MEER... GAME OVER!")
    else:
        print("JE HEBT DE NACHT OVERLEEFD!")

if __name__ == "__main__":
    start_game()
