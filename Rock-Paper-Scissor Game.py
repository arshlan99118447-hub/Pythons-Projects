import random
import emoji
from colorama import Fore

rk1 = emoji.emojize(":rock:") * 15
pap1 = emoji.emojize(":page_facing_up:") * 15
sci1 = emoji.emojize(":scissors:") * 15

print(rk1 + " " + pap1 + " " + sci1)
print(Fore.LIGHTYELLOW_EX + "################################# \t\t ROCK PAPER SCISSOR GAME"
                            "\t  ################################")
print(rk1 + " " + pap1 + " " + sci1)

rk = emoji.emojize(":rock:")
pap = emoji.emojize(":page_facing_up:")
sci = emoji.emojize(":scissors:")
print(Fore.WHITE)

name = input(Fore.RED + "\nPlease ONLY ENTER YOUR NAME TO PLAY THE GAME =")

if name == name:
    print(Fore.WHITE + f"{name} is allowed to play game " + " " + "rock" + rk + "paper" + pap + "scissor" + sci + "game")

    while True:
        list1 = ["rock", "paper", "scissor"]
        player1 = random.choice(list1) # player1 is the computer

        player2 = input(
            "choose anyone option from" + " " + "rock" + rk + " " + "paper" + pap + " " + "scissor" + sci + " " + "=")
        if player1 == "rock":
            if player2 == "scissor":
                print("player1 selected :" + "rock" + rk)
                print("player2 selected:" + "scissor" + sci)
                print("player1 has won :" + "rock" + rk + "breaks the scissor" + sci)
                print()

        if player1 == "rock":
            if player2 == "rock":
                print("player1 selected :" + "rock" + rk)
                print("player2 selected:" + "rock" + rk)
                print("game has tied:" + "player1 and player2 selected same" + rk)
                print()

        if player1 == "rock":
            if player2 == "paper":
                print("player1 selected :" + "rock" + rk)
                print("player2 selected:" + "paper" + pap)
                print("player2 has won :" + "paper" + pap + "covers the rock" + rk)
                print()

        if player1 == "scissor":
            if player2 == "scissor":
                print("player1 selected :" + "scissor" + sci)
                print("player2 selected:" + "scissor" + sci)
                print("game has tied :" + "player1 and player2 selected same option" + sci)
                print()

        if player1 == "scissor":
            if player2 == "rock":
                print("player1 selected :" + "scissor" + sci)
                print("player2 selected:" + "rock" + rk)
                print("player2 has won :" + "rock" + rk + "breaks the scissor" + sci)
                print()

        if player1 == "scissor":
            if player2 == "paper":
                print("player1 selected :" + "scissor" + sci)
                print("player2 selected:" + "paper" + pap)
                print("player1 has won :" + "scissor" + sci + "cuts the paper" + pap)
                print()

        if player1 == "paper":
            if player2 == "scissor":
                print("player1 selected :" + "paper" + pap)
                print("player2 selected:" + "scissor" + sci)
                print("player2 has won :" + "scissor" + sci + "cuts the paper" + pap)
                print()

        if player1 == "paper":
            if player2 == "paper":
                print("player1 selected :" + "paper" + pap)
                print("player2 selected:" + "paper" + pap)
                print("game has tied :" + "player1 and player2 selected same option" + pap)
                print()

        if player1 == "paper":
            if player2 == "rock":
                print("player1 selected :" + "rock" + rk)
                print("player2 selected:" + "paper" + pap)
                print("player2 has won :" + "paper" + pap + "covers the rock" + rk)
                print()

        if player2 == "exit":
            print("you have stopped the game")
            break


