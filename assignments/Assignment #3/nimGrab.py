#Brooke Dotterweich  10/8/2025 Assignment #3
#A game where you play against the computer or a human by taking items until there is one item left

import random 

print("The Game NIMGRAB!!")
print("By: Brooke Dotterweich")
print("[COM S 127 1]")

def playingHuman():
    item = random.randint(20,25)
    turn = 1
    print("| " * item)
    print("There are " , item , " sticks.")
    while item >= 0:
        while True:
            player1 = input("How many items do you want to take?[1-3]")
            if player1 != "1" and player1 != "2" and player1 != "3":
                print("ERROR: You did not input the right range, please try again.")
                player1=input("How many sticks would you like to take? [1-3]")
            if turn % 2 == 0:
                print("Its player 1 turn: ")
                turn -= 1
            elif turn % 2 != 0:
                print("its player 2 turn: ")
                turn += 1
            if player1.isdigit():
                player1 = int(player1)
                break 

        if player1 == 1 or player1 == 2 or player1 == 3:
            item = item - player1
            if item <0:
                item = 0
        print("Items left: ", item)
        print("|" * item)
        if item == 0 and turn % 2 != 0:
            print("Player 1 wins!")
            main()
            flag = False 
            break
        elif item == 0 and turn % 2 == 0:
            print("Player 2 wins!")
            main()
            flag = False
            break

        
                      
def playingComputer():
    item = random.randint(20,25)
    print("|" * item)
    print(f"There are " , item , " sticks.")
    turn = 1
    while item > 0:
        while True: 
            print("It is the humans turn: ")
            player1 = (input("How many sticks would you like to take?:  [1-3]"))
            if player1 != "1" and player1 != "2" and player1 != "3":
                print("ERROR: You did not input the right range, please try again.")
                player1=input("How many sticks would you like to take? [1-3]")
            if turn % 2 == 0:
                turn -= 1
            elif turn % 2 != 0:
                turn += 1
            if player1.isdigit() :
                player1 = int(player1)
                break
            else:
                print("ERROR: invalid")
        if player1 == 1 or player1 == 2 or player1 ==3:
            item = item - player1
            if item <0:
                item = 0
            print("items left: ", item)
            print("|" * item)
            computer = random.randint(1,3)
            if item == 4:
                computer = 3
            elif item == 3:
                computer = 2
            elif item == 2:
                computer = 1
            elif item == 1:
                computer = 1
            elif item <= 0:
                computer = 0
        if item>0: 
            item = item - computer
            print("Its the computers turn: ")
            print("The computer took ", computer, "sticks.")
            print("Items left", item)
            print("|" * item)
    
        if item == 0 and turn % 2 != 0:
            print("Human wins!")
            main()
            break
        elif item == 0 and turn % 2 == 0:
            print("Computer wins!")
            main()
            break        
    


def main():
    game = True 
    flag_choice = True
    menu = input("Would you like to [p]lay, [r]ead the rules, or [q]uit? ")
    while game: 
        if menu == "p":
            if flag_choice: 
                humOrCom = input("Do you want to play against a [h]uman or [c]omputer?")
            if humOrCom == "h":
                playingHuman()
            elif humOrCom == "c":
                playingComputer()
            else:
                print("That is not an option please try again")
                options = ["c" , "h"]
                while flag_choice:
                    option = print("Would you like to play againt [h]uman or a [c]omputer?")
                    if option in options: 
                        flag_choice = False

        elif menu == "r":
            print("Players will take turns removing items from a row.")
            print("When it is your turn, you will choose any number of objects from that pile.")
            print("The player who takes the last item looses.")
            print("You may not more items than there is currently in the row.")
            main()

        elif menu == "q":
            game = False
            print("Goodbye!") 
            break

        else: 
            print("That is not an option, please try again.")
            main()

if __name__ == "__main__":
    main()