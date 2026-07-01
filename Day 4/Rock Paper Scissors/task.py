import random

rock = '''
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
'''

paper = '''
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
'''

scissors = '''
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
'''

game_guesses = [rock, paper, scissors]

player_choice = int(input("Pick 0 for Rock, 1 for Paper, 2 for Scissors: "))

if player_choice >= 0 and player_choice <= 2:
    print (game_guesses[player_choice])

computer_choice = random.randint(0,2)

print(game_guesses[computer_choice])

if player_choice == computer_choice:
    print("Draw")
elif player_choice == 0 and computer_choice == 2:
    print("You win")
elif player_choice == 1 and computer_choice == 0:
    print("You win")
elif player_choice == 2 and computer_choice == 1:
    print("You win")
else :
    print("You lose")


#Incorrect attempt, trying new method

# user_input = input(f"Chose 1 for rock, 2 for paper, 3 for scissors: ")
#
# if int(user_input) > 3 or int(user_input) < 1:
#     print("Invalid Input")
#
# computer_choice = random.randint(1, 3)
#
# if user_input == 1 :
#     print (rock)
#
# if user_input == 2 :
#     print (paper)
#
# if user_input == 3 :
#     print (scissors)
#
# if user_input == computer_choice:
#     print("Draw")
# elif user_input == 1 and computer_choice == 2:
#     print("You win")
# elif user_input == 2 and computer_choice == 1:
#     print ("You win")
# elif user_input == 3 and computer_choice == 2:
#     print ("You win")
# else :
#     print("You lose")