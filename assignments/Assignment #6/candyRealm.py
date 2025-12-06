import random 
import sys

COLORS = ['M','R','B','G','Y','C']
BOARD_LENGTH = 25
G = 'GOAL'
S = 'START'

def input_int(prompt, min_val=None, max_val=None):
    while True:
        s = input(prompt).strip()
        try:
            val = int(s)
        except ValueError:
            print("That wasn't an integer. Try again.")
            continue
        if (min_val !=None and val < min_val) or (max_val !=None and val > max_val):
            range = ""
            if min_val != None and max_val != None:
                range = f" between {min_val} and {max_val}"
            elif min_val != None:
                range = f" >= {min_val}"
            elif max_val != None:
                range = f" <= {max_val}"
            print(f"Please enter an integer{range}.")
            continue
        return val

def input_choice(prompt, choices):
    choices = [c.lower() for c in choices]
    while True:
        s = input(prompt).strip().lower()
        if s == '':
            print("Please enter a choice.")
            continue
        if s in choices:
            return s
        print(f"Please enter one of: {', '.join(choices)}")

def pause():
    input("Press [ENTER] To Continue...")

def build_deck(colors, copies):
    deck = []
    for i in range(copies):
        deck.extend(colors)
    return deck[:]

def shuffle_deck(deck):
    random.shuffle(deck)

def draw_card(deck, trash, colors, copies):

    if not deck:
        if trash:
            deck.extend(trash)
            trash.clear()
            shuffle_deck(deck)
        else:
            deck.extend(build_deck(colors, copies))
            shuffle_deck(deck)
    card = deck.pop(0)
    trash.append(card)
    return card, deck, trash

def setup_board(colors, length):

    board = [S]
    for i in range(length):
        board.append(random.choice(colors))
    board.append(G)
    return board

def display_board(board, positions):
    tokens = []
    for i in range(len(board)):
        tok = board[i]        
        tokens.append(tok)
    print()
    print("BOARD:")
    print(" ".join(tokens))
    player_line = []
    for i in range(len(board)):
        names_here = []
        for p_idx in range(len(positions)):
            pos = positions[p_idx]
            if pos == i:

                names_here.append(str(p_idx+1))
        if names_here:
            player_line.append("".join(names_here))
        else:
            player_line.append('.')
    print(" ".join(player_line))
    print()

def move_to_next_color(position, color, board):

    for idx in range(position + 1, len(board)):
        if board[idx] == color:
            return idx
    return len(board) - 1

def moveplay(pos, card, board):

    if card not in COLORS:
        return pos
    return move_to_next_color(pos, card, board)


def ai_choose_action():
 
    r = random.random()
    if r < 0.85:
        return 'd'
    else:
        return 's'


def create_players(playerCount):

    players = []
    for i in range(4):
        if i < playerCount:
            players.append({'type': 'H', 'name': f'Player {i+1} (HUMAN)'})
        else:
            players.append({'type': 'C', 'name': f'Player {i+1} (COMPUTER)'})
    return players


def play_game(playerCount, copies):
    colors = COLORS[:]
    board = setup_board(colors, BOARD_LENGTH)
    deck = build_deck(colors, copies)
    shuffle_deck(deck)
    discard = []
    players = create_players(playerCount)
    positions = [0, 0, 0, 0]  
    current = 0
    goal_index = len(board) - 1

    print("Initial deck (top->bottom):")
    print(" ".join(deck))
    pause()

    while True:
        display_board(board, positions)
        p = players[current]
        print(f"Player {current+1}: {p['name']}")
        if p['type'] == 'H':
            action = input_choice("Would you like to [d]raw a card, [s]huffle the deck, or [q]uit?: ", ['d', 's', 'q'])
            if action == 'q':
                print("Quitting to main menu...")
                return
            if action == 's':
                shuffle_deck(deck)
                print(f"Player {current+1} (HUMAN) has shuffled the deck!")
                pause()
                current = (current + 1) % 4
                continue
            card, deck, discard = draw_card(deck, discard, colors, copies)
            print(f"Player {current+1} (HUMAN) has drawn: {card}")
            newpos = moveplay(positions[current], card, board)
            steps = newpos - positions[current]
            if steps <= 0:
                print(f"Player {current+1} (HUMAN) does not move.")
            else:
                print(f"Player {current+1} (HUMAN) moves forward {steps} space(s)!")
            positions[current] = newpos
            pause()
        else:
            ai_action = ai_choose_action()
            if ai_action == 's':
                shuffle_deck(deck)
                print(f"Player {current+1} (COMPUTER) has shuffled the deck!")
                pause()
                current = (current + 1) % 4
                continue
            card, deck, discard = draw_card(deck, discard, colors, copies)
            print(f"Player {current+1} (COMPUTER) has drawn: {card}")
            newpos = moveplay(positions[current], card, board)
            steps = newpos - positions[current]
            if steps <= 0:
                print(f"Player {current+1} (COMPUTER) does not move.")
            else:
                print(f"Player {current+1} (COMPUTER) moves forward {steps} spaces!")
            positions[current] = newpos
            pause()

        if positions[current] == goal_index:
            print()
            print(f"*** Player {current+1} ({players[current]['name']}) WINS!!!")
            print("Final board:")
            display_board(board, positions)
            pause()
            return

        current = (current + 1) % 4


def show_instructions():
    print()
    print("CANDY REALM! Instructions:")
    print("4 players total some can be humans and others can be your computer or AI. Each turn the player may shuffle the deck or draw the top card. Drawing a color card moves you forward to the next square of that color. First to reach the end wins.")


def main():
    print("Candy Realm!")
    print("By: Brooke Dotterweich")
    print("[COM S 1270 (1)]")
    while True:
        choice = input("MAIN MENU: [p]lay game, [i]nstructions, or [q]uit?: ")
        if choice == 'q':
            print("Goodbye!")
            sys.exit(0)
        elif choice == 'i':
            show_instructions()
            continue
        elif choice == 'p':
            playerCount = int(input("How Many Human Players [1] - [4]?: "))
            while playerCount !=1 and playerCount!=2 and playerCount!=3 and playerCount!=4:
                print("Please enter a number 1-4")
                playerCount = int(input("How Many Human Players [1] - [4]?: "))

            copies = int(input("How Many Copies Of Each Card [1] - [5]?: "))
            while copies!=1 and copies!=2 and copies !=3 and copies!=4 and copies!=5:
                print("Please enter a number 1-5")
                copies = int(input("How Many Copies Of Each Card [1] - [5]?: "))

            play_game(playerCount, copies)
        else:
            print("Please choose p, i, or q.")

if __name__ == '__main__':
    main()