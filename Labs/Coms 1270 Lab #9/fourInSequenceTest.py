from fourInSequence import (
    createBoard,
    placePiece,
    checkWinner,
    checkDraw,
    checkAdjacent,
    checkForNextMoveWin,
    getPlayerPiece,
)


def test_checkWinner_horizontal():
    board = createBoard(7, 6)
    piece = getPlayerPiece(1)

    for c in range(4):
        placePiece(board, 5, c, piece)

    assert checkWinner(board, 1) == True


def test_checkWinner_vertical():
    board = createBoard(7, 6)
    piece = getPlayerPiece(2)

    for r in range(5, 1, -1):
        placePiece(board, r, 3, piece)

    assert checkWinner(board, 2) == True


def test_checkWinner_diagonal_positive():
    board = createBoard(7, 6)
    p = getPlayerPiece(1)

    placePiece(board, 5, 0, p)
    placePiece(board, 4, 1, p)
    placePiece(board, 3, 2, p)
    placePiece(board, 2, 3, p)

    assert checkWinner(board, 1) == True


def test_checkWinner_diagonal_negative():
    board = createBoard(7, 6)
    p = getPlayerPiece(2)

    placePiece(board, 2, 0, p)
    placePiece(board, 3, 1, p)
    placePiece(board, 4, 2, p)
    placePiece(board, 5, 3, p)

    assert checkWinner(board, 2) == True


def test_checkWinner_false():
    board = createBoard(7, 6)
    assert checkWinner(board, 1) == False



def test_checkDraw_full_board_true():
    board = createBoard(7, 6)
   
    for r in range(6):
        for c in range(7):
            placePiece(board, r, c, "X")

    assert checkDraw(board) == True


def test_checkDraw_false_if_empty_exists():
    board = createBoard(7, 6)
   
    for r in range(6):
        for c in range(7):
            placePiece(board, r, c, "X")
    placePiece(board, 0, 0, getPlayerPiece(0))

    assert checkDraw(board) == False



def test_checkForNextMoveWin_horizontal():
    board = createBoard(7, 6)
    p = getPlayerPiece(1)

    for c in range(3):
        placePiece(board, 5, c, p)

    assert checkForNextMoveWin(board, 1) == 3


def test_checkForNextMoveWin_vertical():
    board = createBoard(7, 6)
    p = getPlayerPiece(1)

    placePiece(board, 5, 2, p)
    placePiece(board, 4, 2, p)
    placePiece(board, 3, 2, p)

    assert checkForNextMoveWin(board, 1) == 2


def test_checkForNextMoveWin_none():
    board = createBoard(7, 6)
    assert checkForNextMoveWin(board, 1) == -1



def test_checkAdjacent_finds_adjacent_column():
    board = createBoard(7, 6)
    p = getPlayerPiece(1)

    placePiece(board, 5, 3, p)

    result = checkAdjacent(board, 1)

    assert result in [2, 3, 4]


def test_checkAdjacent_returns_minus_one_if_no_adjacent():
    board = createBoard(7, 6)
    assert checkAdjacent(board, 1) == -1