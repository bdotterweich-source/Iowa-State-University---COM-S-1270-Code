
import random 

def generateComputerMove():
    return random.choice(["Rock", "Paper", "Scissors"])

def determineWinner(human, computer):
    if human == computer:
        return "Draw"

    if human == "Rock":
        return "Rock" if computer == "Scissors" else "Paper"

    if human == "Paper":
        return "Paper" if computer == "Rock" else "Scissors"

    if human == "Scissors":
        return "Scissors" if computer == "Paper" else "Rock"


def playRound(humanMove):
    computerMove = generateComputerMove()
    winner = determineWinner(humanMove, computerMove)

    if winner == humanMove:
        return "Human Wins!"
    elif winner == computerMove:
        return "Computer Wins!"
    else:
        return "It's a Draw!"



def main():
    print("Welcome to Rock, Paper, Scissors!")
    while True:
        try:
            rounds = int(input("How many rounds (must be odd)? "))
            if rounds % 2 == 1 and rounds > 0:
                break
            print("Please enter a positive odd number.")
        except ValueError:
            print("Invalid input.")

    humanWins = 0
    computerWins = 0
    neededToWin = rounds // 2 + 1

    for roundNum in range(1, rounds + 1):
        print(f"\nRound {roundNum}:")

        while True:
            humanMove = input("Choose Rock, Paper, or Scissors: ").capitalize()
            if humanMove in ["Rock", "Paper", "Scissors"]:
                break
            print("Invalid move.")

        result = playRound(humanMove)
        print("Result:", result)

        if result == "Human Wins!":
            humanWins += 1
        elif result == "Computer Wins!":
            computerWins += 1

        if humanWins >= neededToWin or computerWins >= neededToWin:
            break

    print("\nFinal Score:")
    print("Human: ", humanWins)
    print("Computer: ", computerWins)

    if humanWins > computerWins:
        print("You win the game!")
    elif computerWins > humanWins:
        print("Computer wins the game!")
    else:
        print("It's a tie!")


if __name__ == "__main__":
    main()