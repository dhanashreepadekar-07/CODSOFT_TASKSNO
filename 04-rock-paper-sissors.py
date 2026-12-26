import random

print("ROCK - PAPER - SCISSORS GAME")

user_score = 0
computer_score = 0

while True:
    print("Choose your move: ")
    print("1.Rock")
    print("2.Paper")
    print("3.Scissors")

    user_choice = input("Enter your choice (1, 2, or 3): ")

    if user_choice not in ["1", "2", "3"]:
        print("Invalid choice! Please try again.")
        continue

    computer_choice = random.choice(["1", "2", "3"])

    print("You took a move: ", user_choice)
    print("Computer took a move: ", computer_choice)

    if user_choice == computer_choice:
        print("It's a tie buddy!")

    elif (user_choice == "1" and computer_choice == "3") or \
         (user_choice == "2" and computer_choice == "1") or\
         (user_choice == "3" and computer_choice == "2"):
        print("You win buddy!")
        user_score += 1

    else:
        print("Oops! Computer wins")
        computer_score += 1

    print("\n")
    print("---Score---")
    print("Your current score: ", user_score)
    print("Computer current score: ", computer_score)

    print("\n Do you want to play again?")
    play_again = input("yes/no: ").lower()

    if play_again != "yes":
      break

print("\n")
print("Final Score")
print("Your score: ", user_score)
print("Computer score: ", computer_score)
print("Thanks for playing!") 