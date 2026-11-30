#BeatTheDealer.py


"""This program is dice game. They player will get $100 starting out and goal
of the game in to beat the dealer by getting or getting closer to 21."""

import random

def roll_dice ():
    die1 = random.randrange(1,7)
    die2 = random.randrange(1,7)
    print(f"Rolled: {die1} and {die2}")
    return die1 + die2

def player_turn():
    p_total = 0
    p_total += roll_dice()
    print(f"Your total: {p_total}")
    decsion = str(input("Roll again or stay? (R/S):"))
    decsion = decsion.upper()
    
    while decsion == "R":
        if p_total <=21:
            p_total += roll_dice()
            print(f"Your total: {p_total}")
            if p_total > 21:
                break
            else:
                decsion = str(input("Roll again or stay? (R/S):"))
                decsion = decsion.upper()
    if p_total > 21:
        p_total = 0
    return p_total
    
   
def dealer_turn():
    d_total = 0
    balance = player_balance
    d_total += roll_dice()
    print(f"Dealer's total: {d_total}")
    while d_total < 17:
        d_total += roll_dice()
        print(f"Dealer's total: {d_total}")
    if d_total > 21:
        d_total = 0
        n_balance = balance + wager
        print(f"You win: ${wager}")
        print(f"Your balance: ${balance + wager}")
    else:
        if p_total <= 21:
            if d_total > p_total:
                n_balance = balance - wager
                print(f"You lost: ${wager}")
                print(f"Your balance: ${balance - wager}")
            elif p_total > d_total:
                n_balance = balance + wager
                print(f"You win: ${wager}")
                print(f"Your balance: ${balance + wager}")
            elif p_total == d_total:
                n_balance = balance
                print("It's a tie.")
                print(f"Your balance: ${balance}")
    return n_balance
    
print("WELCOME TO BEAT THE DEALER!")
s_decsion = str(input("Do you want to play? (Y/N):"))
s_decsion = s_decsion.upper()
player_balance = 100
total = player_balance
while s_decsion == "Y":
    print(f"Your balance: ${player_balance}")
    wager = int(input("Enter your wager, Between $1 and your balance:"))
    while wager < 1 or wager > player_balance:
        print("Invalid wager.")
        wager = int(input("Enter your wager, Between $1 and your balance:"))
    p_total = player_turn()
    if p_total == 0:
        total = player_balance - wager
        print("Bust, you lose")
        print(f"You lost: ${wager}")
        print(f"Your balance: ${total}")
    else:
        print()
        print("Dealer's turn!")
        total = dealer_turn()
               
    player_balance = total
    print()
    if player_balance == 0:
        break
    s_decsion = str(input("Do you want to play? (Y/N):"))
    s_decsion = s_decsion.upper()

print()
print("GAME OVER!")
print(f"Final balance: ${total}")
print("Thank you for playing")
