#### `Problem 2`: Write a program that take a user input of three angles and will find out whether it can form a triangle or not.

ang1=int(input("enter 1st angle"))
ang2=int(input("enter 2st angle"))
ang3=int(input("enter 3st angle"))

triangle = 180

if ang1 + ang2 + ang3 == triangle:
    print('yes i can form a triangle')
else:
    print('can no')