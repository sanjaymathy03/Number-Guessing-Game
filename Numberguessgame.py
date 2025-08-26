"""
3. Number Guessing Game
Problem Statement: Create an interactive number guessing game with multiple difficulty levels and game statistics tracking.
Requirements:
    • Generate a random number within a specified range
    • Implement three difficulty levels:
        ◦ Easy: 1-50, 10 attempts
        ◦ Medium: 1-100, 7 attempts
        ◦ Hard: 1-200, 5 attempts
    • Provide hints after each guess (too high, too low, very close)
    • Track game statistics: games played, games won, average attempts, best score
    • Implement a scoring system based on attempts used
    • Allow multiple rounds with option to change difficulty
    • Save and load player statistics from a file
    • Display game history and leaderboard
Game Features:
    • Input validation for numeric entries
    • Option to quit mid-game
    • Hint system: "very close" when within 5 numbers g
    • Warm/cold hints based on distance from target
    • Time tracking for each game
Bonus Points:
    • Multiple player support with individual statistics
    • Custom range selection
    • Achievement system (win 5 in a row, guess in 1 try, etc.)
    • Graphical progress indicator
    • Sound effects or ASCII art
Test Cases:
    • Invalid input (letters, symbols, out of range)
    • Edge cases (guessing the boundaries)
    • Quitting mid-game
    • Playing multiple consecutive games
    • Statistics persistence across program restarts
"""
import random
import winsound
import pygame

def play_sound(filename):
    pygame.mixer.init()
    pygame.mixer.music.load(filename)
    pygame.mixer.music.play()
    while pygame.mixer.music.get_busy():  # Wait until sound finishes
        continue

def easy_mode():
    chances=10
    print("Your number ranges between 1 to 50")
    while True:
        user_input=input("What is your guess: ")
        if not user_input.isdigit():
            print("Invalid Input!")
            continue

        number=int(user_input)
        chances-=1
        if chances==0:
            play_sound("LOst.mp3")
            print("You've Exceeded Your Guesses\n")
            print(f"The Random number is '{rand_number}'")
            quit()
        elif number==rand_number:
            print("You've guessed the correct number: ",rand_number)
            print("CONGRATS YOU'VE WON!!!!!!!!")
            play_sound("Victory.mp3")
            quit()
        else:
            if abs(rand_number-number)<=5:
                print("Very Close")
            elif rand_number>number:
                print("Too Low")
            elif rand_number<number:
                print("Too High")
            print("You've Entered the wrong number, TRY AGAIN!!!")
            print(f"Chances left {chances} \n")


def medium_mode():
    chances=7
    print("Your number ranges between 1 to 100")
    while True:
        user_input = input("What is your guess: ")
        if not user_input.isdigit():
            print("Invalid Input!")
            continue
        number = int(user_input)
        chances-=1
        if chances==0:
            print("You've Exceeded Your Guesses")
            play_sound("LOst.mp3")
            print(f"The Random number is '{rand_number}'")
            quit()
        elif number==rand_number:
            print("You've guessed the correct number: ",rand_number)
            print("CONGRATS YOU'VE WON!!!!!!!!")
            play_sound("Victory.mp3")
            quit()
        else:
            if abs(rand_number - number) <= 5:
                print("Very Close")
            elif rand_number > number:
                print("Too Low")
            elif rand_number < number:
                print("Too High")
            print("You've Entered the wrong number, TRY AGAIN!!!\n")
            print(f"Chances left {chances} \n")


def hard_mode():
    chances=5
    print("Your number ranges between 1 to 200")
    while True:
        user_input = input("What is your guess: ")
        if not user_input.isdigit():
            print("Invalid Input!")
            continue
        number = int(user_input)
        chances-=1
        if chances==0:
            print("You've Exceeded Your Guesses")
            print(f"The Random number is '{rand_number}'")
            play_sound("LOst.mp3")
            quit()
        elif number==rand_number:
            print("You've guessed the correct number: ",rand_number)
            print("CONGRATS YOU'VE WON!!!!!!!!")
            play_sound("Victory.mp3")
            quit()
        else:
            if abs(rand_number - number) <= 5:
                print("Very Close")
            elif rand_number > number:
                print("Too Low")
            elif rand_number < number:
                print("Too High")
            print("You've Entered the wrong number, TRY AGAIN!!!\n")
            print(f"Chances left {chances} \n")


print("Welcome to the number guessing games!")
option=input("Enter your difficulty [EASY | MEDIUM | DIFFICULT]: ").lower()
if option=="easy":
        rand_number=random.randint(1,50)
        easy_mode()

elif option=="medium":
        rand_number = random.randint(1, 100)
        medium_mode()

elif option=="hard":
        rand_number = random.randint(1, 200)
        hard_mode()
else:
    print("Invalid Option")

