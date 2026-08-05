import random

while True:

    print("=====Number Guessing Game=====")
    print("1.) Easy level(1-50)")
    print("2.) Moderate level(1-100)")
    print("3.) Difficult level(1-250)")
    print("4.) Exit")

    choice = int(input("Choose difficulty level: "))
    attempt = 0

    if choice == 1:
        comp = random.randint(1,50)
        limit = 50

    elif choice == 2:
        comp = random.randint(1,100)
        limit = 100

    elif choice == 3:
        comp = random.randint(1,250)
        limit = 250

    elif choice == 4:
        print("Good bye")
        exit()

    else:
        print("Invalid choice")

    while True:
        try:
            user_num = int(input(f"Guess number(1-{limit}): "))
            attempt+=1

            if comp == user_num:
                print("Hurreyyy!! You guessed right 🎉🎉")
                print(f"You guessed in {attempt} attempts")
                break

            elif comp > user_num:
                print("You guessed too low!")

            else:
                print("You guessed too high!")
        
        except ValueError:
            print("Please enter numbers only!")

    play_again = input("Do you want to play again? (Yes/No): ").lower()

    if play_again == "no":
        print("Thanks for playing")
        break

