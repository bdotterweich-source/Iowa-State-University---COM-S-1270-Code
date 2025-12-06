
import random
import sys

def printTitleMaterial():

    print("Four In Sequence!")
    print()

    print("By: Brooke Dotterweich")
    print("[COM S 127 B]")
    print()

def initialChoice():

    choice = input("Choice? [p]lay, [i]nstructions, [q]uit: ")
    while choice != "p" and choice != "i" and choice != "q":
        print("ERROR: Please enter 'p', 'i', or 'q'...")
        choice = input("Choice? [p]lay, [i]nstructions, [q]uit: ")
    return choice

def chooseNumPlayers():

    numPlayers = int(input("Number of Players? [1] / [2]: "))
    while numPlayers != 1 and numPlayers != 2:
        print("ERROR: Please enter either 1 or 2...")
        numPlayers = int(input("Number of Players? [1] / [2]: "))
    return numPlayers

def printBanner():
    """Prints out a nice header to delineate the game from the previous text output.
    """
    print("#######################################################################")
    print()
    print("~~ Starting New Round ~~")
    print()

def getPlayerPiece(playerNumber):
 
    piece = ""
    if playerNumber == 0:
        piece = "."
    elif playerNumber == 1:
        piece = "X"
    elif playerNumber == 2:
        piece = "O"
    return piece

def createBoard(width, height):
   
    empty = getPlayerPiece(0)
    board = []
    for i in range(0, height):
        board.append([])
        for j in range(0, width):
            board[i].append(empty)
    return board

def printBoard(board):
    
    for row in board:
        for column in row:
            print(column, end="")
        print()
    for i in range(0, len(board[0])):
        print(i, end="")
    print()
    print()

def getColumnInt(board, playerNumber):
   
    return int(input("Player {0}, please select a column between (0-{1}): ".format(playerNumber, len(board[0]) - 1)))

def getInputInRange(board, playerNumber):
   
    col = getColumnInt(board, playerNumber)
    while col < 0 or col > len(board[0]) - 1:
        print("ERROR: Value must be between (0-{0}). You entered: {1}".format(len(board[0]) - 1, col))
        col = getColumnInt(board, playerNumber)
    return col

def getHumanInput(board, playerNumber):

    col = getInputInRange(board, playerNumber)
    while getOpenRow(board, col) == -1:
        print("ERROR: Column {0} is full! Please choose a different column...".format(col))
        col = getInputInRange(board, playerNumber)
    return col

def checkForNextMoveWin(board, playerNumber):

  
    empty = getPlayerPiece(0)
    piece = getPlayerPiece(playerNumber)


    # iterate through all columns, assigning each column number to the loop variable
    for col in range(len(board[0])):
        # use getOpenRow() to check if the column has an open row, and return the row number if there is one
        row=getOpenRow(board,col)
        # if the column has an open row, meaning getOpenRow() did not return -1, then perform several logical steps
        if row!=1:
            # set the board, at the location [row][col] to be the player piece found above with the placePiece() function
            placePiece(board,row,col,piece)
            # use checkWinner() to see if there is a winning move that resulted from changing the board on the line above
            if checkWinner(board,playerNumber):
                # if there was a winning move found, reset the board, at the location [row][col] to be the empty piece found above with the placePiece() function
                placePiece(board,row,col,empty)
                # if there was a winning move found, immediately return the current column number
                return col
            # reset the board, at the location [row][col] to be the empty piece found above with the placePiece() function
            placePiece(board,row,col,empty)

    # return -1, as there was no winning move found
    return -1

def checkAdjacent(board, playerNumber):

    col = -1
    piece = getPlayerPiece(playerNumber)
    adjacents = []

   

    for column in range(0, len(board[0])):
        row = getOpenRow(board, column)
        if row != -1:
            # upper left piece (up one row, left one column)
            #
            # do a check to ensure we don't get an 'index out of range' error
            if row - 1 >= 0 and column - 1 >= 0:
                # do a check to see if the board location under consideration is equal to the piece found above
                if board[row-1][column-1] == piece:
                    # append the column under consideration to the 'adjacents' list
                    adjacents.append(column)

            # left piece (left one column)
            #
            # ensure we don't get an 'index out of range' error
            if column-1>=0:
                # do a check to see if the board location under consideration is equal to the piece found above
                if board[row][column-1]==piece:
                    # append the column under consideration to the 'adjacents' list
                    adjacents.append(column)

            # lower left piece (down one row, left one column)
            # 
            # ensure we don't get an 'index out of range' error
            if row+1<len(board) and column-1>=0:

                # do a check to see if the board location under consideration is equal to the piece found above
                if board[row+1][column-1]==piece:
                    # append the column under consideration to the 'adjacents' list
                    adjacents.append(column)

            # lower piece (down one row)
            # 
            # ensure we don't get an 'index out of range' error
            if row+1<len(board):
                # do a check to see if the board location under consideration is equal to the piece found above
                if board[row+1][column]==piece:
                    # append the column under consideration to the 'adjacents' list
                    adjacents.append(column)

            # lower right piece (down one row, right one column)
            if row+1<len(board) and column+1<len(board[0]):
            # ensure we don't get an 'index out of range' error

                # do a check to see if the board location under consideration is equal to the piece found above
                if board[row+1][column+1]==piece:
                    # append the column under consideration to the 'adjacents' list
                    adjacents.append(column)

            # right piece (right one column)
            if column+1<len(board[0]):
            # ensure we don't get an 'index out of range' error
                if board[row][column+1]==piece:
                # do a check to see if the board location under consideration is equal to the piece found above
                    adjacents.append(column)
                   


 
            if row-1>0 and column+1<len(board[0]):

                if board[row-1][column+1]==piece:

                    adjacents.append(column)
 


    if len(adjacents) > 1:
        randVal = random.randrange(0, len(adjacents))
        col = adjacents[randVal]

    
    return col

def getComputerInput(board, currentPlayerTurn):
 
    opponentPlayerTurn = switchTurns(currentPlayerTurn)
    
  
    col = checkForNextMoveWin(board, currentPlayerTurn)
   
    if col == -1:
        col = checkForNextMoveWin(board, opponentPlayerTurn)


    if col == -1:
        col = checkAdjacent(board, currentPlayerTurn)
    

    if col == -1:
        col = random.randrange(0, len(board[0]))
        while getOpenRow(board, col) == -1:
            col = random.randrange(0, len(board[0]))


    print("Player {0}, please select a column between (0-{1}): {2}".format(currentPlayerTurn, len(board[0]) - 1, col))

    return col

def getOpenRow(board, col):

    empty = getPlayerPiece(0)
    for row in range(len(board) - 1, -1, -1):
        if board[row][col] == empty:
            return row
    return -1

def placePiece(board, row, col, piece):

    board[row][col] = piece

def dropPieceIntoBoard(board, col, playerNumber):
    row = getOpenRow(board, col)
    placePiece(board, row, col, getPlayerPiece(playerNumber))

def checkDraw(board):

    empty = getPlayerPiece(0)

    for row in board:
        for column in row:
            if column==empty:
                return False
    return True

def checkWinner(board, playerNumber):


    piece = getPlayerPiece(playerNumber)


    for row in range(0, len(board)):
        for column in range(0, len(board[0]) - 3):
            if board[row][column] == piece and board[row][column+1] == piece and board[row][column+2] == piece and board[row][column+3] == piece:
                return True

    for row in range(0,len(board)-3):
        for column in range(0,len(board[0])):
            if board[row][column] == piece and board[row+1][column] == piece and board[row+2][column]== piece and board[row+3][column] == piece:
                return True

    for row in range(0,len(board)-3):
        for column in range(0,len(board[0])-3):
            if board[row][column] == piece and board[row+1][column+1] == piece and board[row+2][column+2]==piece and board[row+3][column+3] == piece:
                return True


    for row in range(0,len(board)):
        for column in range(0,len(board[0])-3):
            if board[row][column] == piece and board[row-1][column+1]== piece and board[row-2][column+2] == piece and board[row-3][column+3] == piece: 
                return True 




    return False

def resetGameOptions():
    currentPlayerTurn = 1
    winner = False
    draw = False
    return currentPlayerTurn, winner, draw

def switchTurns(currentPlayerTurn):

    return ((currentPlayerTurn % 2) + 1)

def main():
    running = True
    
    currentPlayerTurn = 1 
    winner = False
    draw = False

    printTitleMaterial()


    while running:
        choice = initialChoice()
        if choice == "p":


            currentPlayerTurn, winner, draw = resetGameOptions()


            numPlayers = chooseNumPlayers()


            board = createBoard(7, 6)

            printBanner()


            printBoard(board)

            while True:
                
  
                if numPlayers == 1:
                    if currentPlayerTurn == 1:
                        col = getHumanInput(board, currentPlayerTurn)
                    elif currentPlayerTurn == 2:
                        col = getComputerInput(board, currentPlayerTurn)
                    else:
                        print("ERROR: currentPlayerTurn is neither 1 or 2! It is actually: {0}".format(currentPlayerTurn))
                        sys.exit()
                elif numPlayers == 2:
                    col = getHumanInput(board, currentPlayerTurn)
                else:
                    print("ERROR: numPlayers is neither 1 or 2! It is actually: {0}".format(numPlayers))
                    sys.exit()

                dropPieceIntoBoard(board, col, currentPlayerTurn)

                printBoard(board)


                winner = checkWinner(board, currentPlayerTurn)

                draw = checkDraw(board)
    
                if winner == True:
                    print("~~ Player {0} ({1}) Wins! ~~".format(currentPlayerTurn, getPlayerPiece(currentPlayerTurn)))
                    print()
                    break
                elif draw == True:
                    print("~~ Draw! ~~")
                    print()
                    break
                else: 
                    print("~~ End Of Player {0} ({1}) Turn ~~".format(currentPlayerTurn, getPlayerPiece(currentPlayerTurn)))
                    print()
                    currentPlayerTurn = switchTurns(currentPlayerTurn)
                    
        elif choice == "i":
            print("For this game users will take turns choosing which row and column to input their piece. Once the user scores four in a row they win. You can play against another player or play against a robot. Take turns dropping your pieces into the board and the one with four in a row wins!")
            pass
        elif choice == "q":
            print("Goodbye!")
            running=False
            pass
        else:
            print("ERROR: Variable 'choice' should have been 'p', 'i', or 'q', but instead was:", choice)
            quit()

if __name__ == "__main__":
    main()