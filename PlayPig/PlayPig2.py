#PlayPig2.py


"""This program is a game of pig. 
A player rolls 2 dice and adds there total.
Keep rolling until you get a total over 100,
Expect if you get a total of 2 (1 and 1), game over.
You lose if you roll 2 before reaching 100.
You win if you reach 100 or whoever get 100 in the fewest rolls."""

import random

def roll_dice():
    die1 = random.randrange(1,7)
    die2 = random.randrange(1,7)
    if die1 + die2 == 12:
        print("You rolled a 6 and a 6. Double Points. Points earned: 24")
        die_total = 24
    elif die1 + die2 == 2:
        print("You rolled a 1 and a 1. You Lose")
        return 0
    else:
        print(f"You rolled a {die1} and a {die2}. Points earned: {die1 + die2}")
        die_total = die1 + die2
    return die_total

def play_pig():
    decision = input("Press ENTER to roll or type STOP: ")
    decision = decision.upper()
    roll_list = []
    while decision != "STOP":
        roll = [roll_dice()]
        if roll == [0]:
            roll_list = []
            break
        roll_list += roll 
        print(sum(roll_list))
        if sum(roll_list) >= 100:
            print(f"Your total is {sum(roll_list)}. You reached 100!")
            decision = "STOP"
        else:    
            decision = input("Press ENTER to roll or type STOP: ")
            decision = decision.upper()
            if decision == "STOP" and sum(roll_list) < 100:
                roll_list = [] 
    return roll_list

score_list = []
len_list = []
play_list = []
print("Welcome to PlayPig!")
play_num = int(input("How many players? "))
while play_num < 2:
    print("Not enough players")
    play_num = int(input("How many players? "))
playcount = 1
while playcount <= play_num:
    play_list += [str(input(f"Enter player{playcount} name: "))]
    playcount += 1 
    
for players in range(len(play_list)):
    print(f"{play_list[players]}, it's your turn")
    score = play_pig()
    if score == []:
        score = []
        len_list += [100]
        score_list += [score]
       
    else:
        score_list += [score]
        len_list += [len(score)]
        
        
s_list = score_list
l_list = len_list
p_list = play_list 
winner = 0
        
print("\nResults:")
while p_list != []:
    print(p_list[0], end = "")
    if s_list[0] == []:
        print(":\tDid not win")
    else:
        print(":\t", end = "")
        print(s_list[0])
    p_list = p_list[1:]
    s_list = s_list[1:]
    
winner = l_list.index(min(l_list))
win = min(l_list)

y = len_list.count(win) 
if win == 100:
    print("No winner this game")
elif y > 1:
    print("We have a tie")
    for i in range(len(len_list)):
        if len_list[i] == win:
           print(f"The winner is {play_list[i]} in {len_list[i]} rolls")
else:    
    print(f"The winner is {play_list[winner]} in {len_list[winner]} rolls!")
    

    
    