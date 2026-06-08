import random

jackpot=random.randint(1,100)

guess= int(input("enter a number"))
counter=1

while guess!= jackpot:
    if guess<jackpot:
        print('guess highert')
    else:
        print('guess lower')

    guess = int(input("enter a number"))
    counter+=1

else:
    print('correct')