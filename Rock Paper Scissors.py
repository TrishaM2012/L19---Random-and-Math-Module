import random
while True:   
    user_action = input("Chose Rock, Paper or Scissors:")
    
    possible_actions = ["Rock","Paper","Scissors"]
    computer_action = random.choice(possible_actions)
    print(f"You choose {user_action}, computer chose {computer_action}")
    
    if user_action == computer_action:
        print("Both players selected {user_action}. It's a Tie!")
    elif user_action == "Rock":
        if computer_action == "Scissors":
            print("Rock smashes Scissors! You Win!!")
        else:
            print("Paper covers Rock! You lose!!")
    elif user_action == "Paper":
        if computer_action == "Rock":
            print("Paper covers Rock! You Win!!")
        else:
            print("Scissors cut Paper! You lose!!")
    elif user_action == "Scissors":
        if computer_action == "Paper":
            print("Scissors cuts Paper! You Win!!")
        else:
            print("Rock Smashes Scissors! You lose!!")
        
    play_again = input("Do you want to play again? (Y or N):")
    if play_again != "Y":
        break