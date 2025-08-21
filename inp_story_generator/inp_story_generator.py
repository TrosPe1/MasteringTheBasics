'''HERE IS MY SIMPLE INPUT STORY GENERATOR'''

import random

def main():

    print("Welcome to Your Random Story Generator")
    
    while True:

        place = input("Here Type A Place that Comes to Your Mind -> ")
        adjective = input("Here type an Adjective That Comes to Your Mind -> ")
        animal = input("Here Type an Animal That Comes to Your Mind -> ")
        verb_past_tense = input("Here Type a verb in Past Tense That Comes to Your Mind -> ")

        story_list = [
            f"Today I went to the {place}. I saw a {adjective} {animal} who {verb_past_tense} loudly!",
            f"In the middle of the {place}, a {adjective} {animal} suddenly {verb_past_tense} right in front of me!",
            f"Everyone at the {place} was shocked when a {adjective} {animal} {verb_past_tense} across the floor!",
            f"I never expected to find a {adjective} {animal} that {verb_past_tense} when I visited the {place}."
        ]

        num_pick = random.randint(0,3)
        story_pick = story_list[num_pick]

        story = story_pick
        print(story)
    
        after_game = input("If you Want to Save Your Story Type Save, if you want to Keep Playing Type Play, or type any button to exit the Game! -> ")
        if after_game.lower() == "save":
            fhand = open("inp_story_generator/stories.txt", "a")
            fhand.write(f"{story}\n\n")
            fhand.close()
        elif after_game.lower() == "play":
            continue
        else:
            break

main()
