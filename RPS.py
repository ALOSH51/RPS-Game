#import Random Library 
import random
#Adding fees within variables ASCII
paper_art = """
    _______
---'   ____)____
          ______)
          _______)
          _______)
---.__________)
"""
rock_art = """   
_______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
"""
scissors_art ="""
    _______
---'   ____)____
          ______)
        __________)
      (____)
---.__(___)
"""
#Game main menu on list
rock = ["Rock" , "Paper" , "Scissors"]
#Ways to win the game on list
paper = [["Paper", "Rock" ],["Rock","Scissors" ],["Scissors" , "Paper"]]
#A collection of drawings to be retrieved later 
rps_art = [rock_art, paper_art , scissors_art]
#Make the bot choose a random option 
bot = random.randint(0,2)
bot_rock = rock[bot]
print(bot_rock)
#Welcome the player 
print("Welcome to the Rock, Paper, Scissors game:")
# Option to request instructions 
support = input ( "Press Enter to continue or type (Help) for the rules " ).capitalize()
if support == "Help":
  print("\n      **********rulse*********\n      1) You choose and the computer chooses \n      2) Rock smashes Scissors -> Rock wins \n      3) Scissors cut Paper -> Scissors win \n      4) Paper covers Rock -> Paper wins\n")
# Informing the player  of the selection 
chooses = input ("Enter your choice (rock, paper, scissors ):").capitalize()
#Assign a value to the variable x in order to determine its option and use graphics. 
if chooses in rock:
  if chooses == "Rock":
    choice_art =0
  elif chooses == "Paper":
    choice_art = 1
  elif chooses == "Scissors":
    choice_art = 2
#Knowing the winner and the loser
if chooses in rock:
  print(f"\nYou have chosen {chooses}\n\n")
  print(rps_art[choice_art])
  print (f"\nThe robot chose {bot_rock}\n\n")
  print(rps_art[bot])
  if chooses == bot_rock:
    print ("You draw You both have the same choice ")
  elif [chooses , bot_rock] in paper:
    print("You win")
    
  else:
    print("You lose")
else:
  print("you choise")
