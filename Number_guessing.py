import random

# print(round(random.random() * 10))
print("choose difficulty:(Hard,Mid,Easy)")
option = str(input("enter the difficulty:").lower())
if option == "hard":
    print("you chose hard.")
    print("1 life")
    life = 1
elif option == "mid":
    print("You chose mid")
    print("5 lifes")
    life = 5
elif option == "easy":
    print("You chose easy")
    print("10 lifes")
    life = 10

num = random.randint(0, 100)

while life != 0:
    guess = int(input("Enter the guess no:"))
    if guess == num:
        print("correct guess")
        break
    else:
        print("wrong guess")
        life = life - 1

    hint = str(input("Do you need a guess:(press Y for Yes or press N for No)").lower())
    if hint == "y":
        if guess > num:
            print("Too high. Guess lower")
        elif guess < num:
            print("Too low. Guess higher")


if life == 0:
    print("Game over!!! You ran out of lives")
    print("The correct number is: ", num)
else:
    print("Congrats You guessed correctly!!! with ", life, " remaining lifes")
