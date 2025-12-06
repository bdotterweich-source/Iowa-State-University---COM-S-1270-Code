import rockPaperScissors


def test_generateComputerMove_returns_valid_choice():
    for i in range(20):  
        choice = rockPaperScissors.generateComputerMove()
        assert choice in ["Rock", "Paper", "Scissors"]



def test_determineWinner_basic_cases():
    assert rockPaperScissors.determineWinner("Rock", "Scissors") == "Rock"
    assert rockPaperScissors.determineWinner("Rock", "Paper") == "Paper"
    assert rockPaperScissors.determineWinner("Rock", "Rock") == "Draw"

    assert rockPaperScissors.determineWinner("Paper", "Rock") == "Paper"
    assert rockPaperScissors.determineWinner("Paper", "Scissors") == "Scissors"

    assert rockPaperScissors.determineWinner("Scissors", "Paper") == "Scissors"
    assert rockPaperScissors.determineWinner("Scissors", "Rock") == "Rock"



def test_playRound_human_wins():
    def fakeComputerMove():
        return "Scissors"
    rockPaperScissors.generateComputerMove = fakeComputerMove

    assert rockPaperScissors.playRound("Rock") == "Human Wins!"


def test_playRound_computer_wins():
    def fakeComputerMove():
        return "Rock"
    rockPaperScissors.generateComputerMove = fakeComputerMove

    assert rockPaperScissors.playRound("Scissors") == "Computer Wins!"


def test_playRound_draw():
    def fakeComputerMove():
        return "Paper"
    rockPaperScissors.generateComputerMove = fakeComputerMove

    assert rockPaperScissors.playRound("Paper") == "It's a Draw!"