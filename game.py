import random as rn

comp_Num = rn.randint(1, 100)
lives = 7

print('Guess The Number between 1 - 100\n')

while lives > 0:
    user_Num = int(input("Enter the number: "))

    if user_Num > comp_Num:
        print('Your Number is Greater! Try Something Smaller')

        lives -= 1
        print(f'You have {lives} lives')

    elif user_Num < comp_Num:
        print('Your Number is Smaller! Try Something Bigger')

        lives -= 1
        print(f'You have {lives} lives')

    elif comp_Num == user_Num:
        print('You Guessed the Correct Number!')
        break

    elif lives == 0:
        print('Tumse na ho payega!')
        print(f'The Number was {user_Num}')