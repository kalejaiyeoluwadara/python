import random


def roll_dice():
    a = random.randint(1,6)
    b = random.randint(1,6)
    return a,b

while True:
    print("Roll the Dice (y/n): ")
    answer = input().lower()

    if(answer == 'y'):
        print(f"({roll_dice()})")

    elif(answer == 'n'):
        print("Thanks for playing!")
        break

    else:
        print("Invalid Choice")
    
   
