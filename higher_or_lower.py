import random

ranks = ["A", "2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K"]
suits = ["Hearts", "Diamonds", "Clubs", "Spades"]
rank_values = {
    "2": 2, "3": 3, "4": 4, "5": 5, "6": 6,
    "7": 7, "8": 8, "9": 9, "10": 10,
    "J": 11, "Q": 12, "K": 13, "A": 14
}


deck = [(rank, suit) for suit in suits for rank in ranks]

deck_copy = deck.copy()
discard_pile = []
lives = 1
choice = ""
streak = 0

def draw_card():
    card = random.choice(deck_copy)
    deck_copy.remove(card)
    discard_pile.append(card)
    print(f"Your card is {card}")
    return card

def higher_or_lower():
    choice = input("Higher or Lower? (H/L)").upper()
    if choice == "H":
        choice = "Higher"
    elif choice == "L":
        choice = "Lower"
    else:
        choice = "You must pick higher or lower..."
    print(choice)
    return choice

def check_card(previous_card):
    global lives
    global streak

    choice = higher_or_lower()
    new_card = draw_card()

    previous_value = rank_values[previous_card[0]]
    new_value = rank_values[new_card[0]]

    if new_value == previous_value:
        print("Same rank... GAME OVER!")
        lives = 0
        return None
    
    if choice == "Higher" and new_value > previous_value:
        streak += 1
        print("Correct!")
        print(f"You are on a {streak} card streak!")
    elif choice == "Lower" and new_value < previous_value:
        streak += 1
        print("Correct!")
        print(f"You are on a {streak} card streak!")
    else:
        print("Wrong choice...GAME OVER!")
        lives = 0
        
    return new_card
    



welcome_screen = True
while welcome_screen:
    print("--------------------------------------------------")
    print("----------WELCOME TO HIGHER OR LOWER!-------------")
    print("--------------THE RULES ARE SIMPLE----------------")
    print("-------------------DEAL A CARD--------------------")
    print("-------------GUESS HIGHER OR LOWER----------------")
    print("-----------IF YOU ARE RIGHT...PLAY ON!------------")
    print("------------SAME RANK...? GAME OVER!--------------")
    print("-----------WRONG CHOICE...? GAME OVER!------------")
    print("--------------------------------------------------")
    print("---------TRY AND MAKE IT THROUGH THE DECK---------")
    print("------------YOU WILL NEED SOME HELP...------------")
    print("----------EARN MONEY WITH CORRECT GUESSES---------")
    print("-----------AND BUY POWER-UPS AT THE SHOP----------")
    print("------------GOOD LUCK...YOU WILL NEED IT----------")
    print("--------------------------------------------------")
    if not input("----------Would you like to play? (Y/N)-----------").upper() == "Y":
        print("----------------------GOODBYE----------------------")
    welcome_screen = False

play_again = "Y"

while play_again == "Y":

    # RESET GAME STATE
    deck_copy = deck.copy()
    discard_pile = []
    lives = 1
    streak = 0

    print("\nStarting new game...\n")

    current_card = draw_card()
    print(f"Your first card is... {current_card}")

    # MAIN GAME LOOP
    while lives > 0 and len(deck_copy) > 0:
        current_card = check_card(current_card)

    print("\nGame Over!")
    print(f"Final streak: {streak}")
    print(f"Cards played: {len(discard_pile)}")

    play_again = input("Would you like to play again? (Y/N) ").upper()

print("Thanks for playing!")

