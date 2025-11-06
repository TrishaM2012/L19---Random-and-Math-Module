import random
playing = True
num =random.randint(10,20)
print(num)
print("I have guessed a number between 10 and 20, Guess the number one at a time")
print("The game ends when you get 1 hero!")

while playing:
    guess = int(input("Enter your guess!:"))
    if num == guess:
        print("You win the game!")
        print("Th number was",num)
        break
    else:
        print("Your guess wansn't right! Please Try Again! \n")
    