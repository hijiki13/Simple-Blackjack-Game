from random import shuffle
from time import sleep


# function to centeer and print text
def mod_print(str_to_mod):
    print(str_to_mod.center(70))


# global var that stores cards for print
to_print = []


# main function
def play():
    # card list
    card_deck = [
        "2♣",
        "3♣",
        "4♣",
        "5♣",
        "6♣",
        "7♣",
        "8♣",
        "9♣",
        "10♣",
        "J♣",
        "Q♣",
        "K♣",
        "A♣",
        "2♦",
        "3♦",
        "4♦",
        "5♦",
        "6♦",
        "7♦",
        "8♦",
        "9♦",
        "10♦",
        "J♦",
        "Q♦",
        "K♦",
        "A♦",
        "2♥",
        "3♥",
        "4♥",
        "5♥",
        "6♥",
        "7♥",
        "8♥",
        "9♥",
        "10♥",
        "J♥",
        "Q♥",
        "K♥",
        "A♥",
        "2♠",
        "3♠",
        "4♠",
        "5♠",
        "6♠",
        "7♠",
        "8♠",
        "9♠",
        "10♠",
        "J♠",
        "Q♠",
        "K♠",
        "A♠",
    ]
    # vars for player/dealer score
    player = dealer = 0

    shuffle(card_deck)

    mod_print("=====LET'S PLAY!=====")

    # Shows first 2 cards
    player = draw_card(player, card_deck, 2)
    mod_print(f"Your score: {player}")

    # Auto win in case of first try 21
    if player == 21:
        mod_print("✨ ✨ ✨  BLACKJACK!!  ✨ ✨ ✨")

        print("Try again? Yes - press Enter;  Exit - press Q")
        if not input():
            to_print.clear()
            play()
        else:
            return

    # Player can ask for a hit until they decide to stand or it's a bust
    mod_print("Hit - press Enter, Stand - press Q:\n")
    action = input()
    while not action:
        player = draw_card(player, card_deck)
        mod_print(f"Your score: {player}")
        if player > 21:
            mod_print("✖ ✖  It's a bust! Better luck next time :)  ✖ ✖")
            print("Try again? Yes - press Enter;  Exit - press Q")
            if not input():
                to_print.clear()
                play()
            else:
                return
        mod_print("Hit - press Enter, Stand - press Q:\n")
        action = input()

    # Dealer gets cards until their score is more or equal to players (jumps to comparing scores) or it's a bust (player wins).
    # clears to_print to only show dealer's cards
    to_print.clear()

    mod_print("=====Dealer's turn:=====")
    while dealer < player:
        dealer = draw_card(dealer, card_deck)
        mod_print(f"Dealer's score: {dealer}")
        if dealer > 21:
            mod_print("✭  It's a bust! You win!  ✭")
            print("Try again? Yes - press Enter;  Exit - press Q")
            if not input():
                to_print.clear()
                play()
            else:
                return

        # Small pause before showing next card (for tension)
        sleep(1)

    # If dealer's score is higher - dealer wins; if score is the same - it's a tie
    if dealer == player:
        mod_print("~~~ It's a tie! ~~~")
        print("Try again? Yes - press Enter;  Exit - press Q")
        if not input():
            to_print.clear()
            play()
        else:
            return
    else:
        mod_print("✖ ✖  Dealer's score is bigger! You lose.  ✖ ✖")

    print("Try again? Yes - press Enter;  Exit - press Q")
    if not input():
        to_print.clear()
        play()
    else:
        return


# Function for drawing cards (and immediately showing them)
def draw_card(person, cards, times=1):
    i = 0
    while i < times:
        cur_card = cards.pop()
        to_print.append(cur_card)
        val = cur_card[:-1]
        if val.isnumeric():
            val = int(val)
            person += val
        else:
            if val == "A":
                if person + 11 > 21:
                    person += 1
                else:
                    person += 11
            else:
                person += 10
        i += 1
    print_card(*to_print)
    return person


# Function for simplistic card graphics
def print_card(*cards):
    lines = []
    for card in cards:
        line = []
        if card[:-1].isdigit() and card[:-1] == "10":
            line.append("┌─────────┐")
            line.append(f"| {card[:-1]}      |")
            line.append("|         |")
            line.append(f"|    {card[-1]}    |")
            line.append("|         |")
            line.append(f"|      {card[:-1]} |")
            line.append("└─────────┘")
        else:
            line.append("┌─────────┐")
            line.append(f"| {card[0]}       |")
            line.append("|         |")
            line.append(f"|    {card[-1]}    |")
            line.append("|         |")
            line.append(f"|       {card[0]} |")
            line.append("└─────────┘")

        lines.append(line)

    i = k = 0
    for j in range(len(lines[i])):
        while k < len(lines):
            print(lines[k][j], end=" ")
            if k == len(lines) - 1:
                print("")
            k += 1
        k = 0
    i += 1
    print()


play()
