'''THIS IS MY ROCK PAPER SCISSORS GAME!'''

import random


ch_list = ["r","p","s"]

def pc_choice():
    choice_num = random.randint(0,2)
    return ch_list[choice_num]

def judge(pc_turn, player_turn):
    if pc_turn == "r" and player_turn == "p":
        return "player"
    elif pc_turn == "r" and player_turn == "s":
        return "pc"
    elif pc_turn == "p" and player_turn == "s":
        return "player"
    elif pc_turn == "p" and player_turn == "r":
        return "pc"
    elif pc_turn == "s" and player_turn == "r":
        return "player"
    elif pc_turn == "s" and player_turn == "p":
        return "pc"

def main():

    print("Welcome to the 5 Round Rock Paper Scissors Game!")
    print("You can either type R for rock, P for Paper, and S for scissors when required!")

    pc_points = 0
    player_points = 0
    counter = 5

    while counter > 0:

        pc_turn = pc_choice()
        player_turn = input("Your turn: ").lower()

        if player_turn not in ch_list:
            print("Type a Valid Move!")
            continue
        else:
            if pc_turn == player_turn:
                print("Tie")
                counter -= 1
                continue
            else:
                winner = judge(pc_turn,player_turn)
                if winner == "pc":
                    print("Round Lost!")
                    pc_points += 1
                    counter -= 1
                else:
                    print("Round Won!")
                    player_points += 1
                    counter -=1

    if pc_points == player_points:
        print("Good Battle, You Got a Tie")
    elif pc_points > player_points:
        print("Better Luck Next Time, You Lost The Game!")
    else:
        print("Good Job! You Won the Game!")

    replay = input("Wanna Play Again? if Yes type -> y if No type -> n")
    if replay.lower == "y":
        main()

main()