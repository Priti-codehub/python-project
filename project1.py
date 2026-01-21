import random

target = random.randint(1,100)

while True:
    user_choice = input("Guess the target or Quit : ")  
    if(user_choice == "Quit"):
        break

    user_choice = int(user_choice)
    if(user_choice == target):
        print("Success : Correct Guess !!")
        break

    elif(user_choice < target):
        print("your number was too small . Take a bigger guess.")
    else: 
        print("your number is too big . Take a smaller guess.")

print("-------GAME OVER-------")




