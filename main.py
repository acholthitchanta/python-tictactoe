from random import randrange 


board = [[1,2,3], [4,5,6],[7,8,9]]
gameEnd = False

def display_board(board):
    for i in range(3):
        print("+-------"*3 + "+")
        print("|       "*3 + "|")
        for j in range(3):
            print("|   " + str(board[i][j])+ "   ", end="")
        print("|")
        print("|       "*3 + "|")
    
    print("+-------"*3 + "+")


def enter_move(board):
    display_board(board)
    # accepts the board's current status, asks the user about their move, 
    # checks the input, and updates the board according to the user's decision.
    move = input("\n Enter your move: ")
    for i in range(3):
        for j in range(3):
            if int(move) == board[i][j]:
                board[i][j] = "O"
        
    

def make_list_of_free_fields(board):
    # The function browses the board and builds a list of all the free squares; 
    # the list consists of tuples, while each tuple is a pair of row and column numbers.
    thelist = []
    
    for i in range(3):
        for j in range(3):
            if board[i][j] != "X" and board[i][j] != "O":
                thelist.append((i,j))
    
    return thelist


def victory_for(board):
    # The function analyzes the board's status in order to check if 
    # the player using 'O's or 'X's has won the game
    playerWin = False
    computerWin = False
    global gameEnd


    for i in range(3):
        if board[i][0] == "O" and board[i][1] == "O" and board[i][2] == "O":
            playerWin = True
            break
        elif board[i][0] == "X" and board[i][1] == "X" and board[i][2] == "X":
            computerWin = True
            break
    
    for i in range(3):
        if board[0][i] == "O" and board[1][i] == "O" and board[2][i] == "O":
            playerWin = True
            break
        elif board[0][i] == "X" and board[1][i] == "X" and board[2][i] == "X":
            computerWin = True
            break
    
    if board[0][0] == "O" and board[1][1] == "O" and board[2][2] == "O":
        playerWin = True

    elif board[0][0] == "X" and board[1][1] == "X" and board[2][2] == "X":
        computerWin = True


    if board[0][2] == "O" and board[1][1] == "O" and board[2][0] == "O":
        playerWin = True

    elif board[0][2] == "X" and board[1][1] == "X" and board[2][0] == "X":
        computerWin = True

    
    if playerWin == True:
        print("You win!")
        gameEnd = True
    
    if computerWin == True:
        print("You lost :(")
        gameEnd = True



def draw_move(board):
    # The function draws the computer's move and updates the board.
    somelist = make_list_of_free_fields(board)

    pick = randrange(len(somelist))


    board[somelist[pick][0]][somelist[pick][1]] = "X"
    

while gameEnd == False:
    victory_for(board)
    if gameEnd == True:
        display_board(board)
    if make_list_of_free_fields(board) == []:
        gameEnd = True
        print("It's a tie!")
    if gameEnd == False:
        draw_move(board)
        enter_move(board)


