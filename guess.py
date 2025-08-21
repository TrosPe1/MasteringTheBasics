'''NUMBER GUESSING GAME'''

import random


#User input for guessing function
def guess():
    while True:
        user_inp = input("Make a guess of an integer: ")
        try:
            guess_num = int(user_inp)
            if 1 <= guess_num <= 10:
                return guess_num
            else:
                print("Please Type an Integer between 1 and 10!")
        except:
            print("Please Type a Valid Integer as Instructed!")

#user input for the last game action
def fin():
    print("You got it!")
    answer = input("Press any button if you want to exit, or type 'more' if you want to continue playing!")
    return answer.lower()


def main():

    print("Welcome to the number guessing game!")

    random_num = random.randint(1, 10)

    while True:

        user_inp = guess()

        #here we check if it is a winning guess or not
        if user_inp < random_num:
            print("Too low, try again!")
            continue
        elif user_inp > random_num:
            print("Too high, try again!")
            continue
        else:
            next_step = fin()
            #if user wants to play again after correct guess we create a new random number and startover, else we stop the script!
            if next_step == "more":
                random_num = random.randint(1, 10)
                continue
            else:
                break

main()

