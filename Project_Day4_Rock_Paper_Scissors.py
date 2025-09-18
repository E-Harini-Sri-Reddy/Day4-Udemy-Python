import random

print("Welcome to Rock, Paper and Scissors!")

rock = '''
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)

rock
'''

paper = '''
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)

paper
'''

scissors = '''
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)

scissors
'''

game = [rock, paper, scissors]
x = int(input("What do you choose? Type 0 for Rock, 1 for Paper or 2 for Scissors.\n"))
if x < 0 or x > 2:
    print("You typed an invalid number. You lose!")
else:
    print("You chose:")
    print(game[x])

    computer = random.randint(0, 2)
    print("Computer chose:")
    print(game[computer])

    if (x == 0 and computer == 2) or (x == 1 and computer == 0) or (x == 2 and computer == 1):
        print("YOU WIN!!!")
    elif x == computer:
        print("It is a draw!!")
    else:
        print("Better luck next time!")