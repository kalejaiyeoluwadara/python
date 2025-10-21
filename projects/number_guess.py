import random
#loop
#generate number


answer = random.randint(1,100)
while True:
    try:
        print(answer)
        guess = int(input())

        if(guess > answer):
         print('Too high!')
        elif(guess < answer):
            print('Too low')
        else:
            print('You won')
            break
    
    except ValueError:
        print("Please enter a valid number")
