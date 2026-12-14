print("Welcome to BlackJack Game developed by Martin. \n   (Created in PyCharm)")

import random
"""ace =11,"""

def deal_card():
    cards=[11,2,3,4,5,6,7,8,9,10,10,10,10]
    c=random.choice(cards)
    return c

def c_score(cards):
    if sum(cards) == 21 and len(cards) == 2:
        return 0

    if 11 in cards and sum(cards)>21:
        cards.remove(11)
        cards.append(1)

    return sum(cards)

def compare(u_score, c_score):
    if u_score == c_score:
        return "Draw"
    elif c_score == 0:
        return "lose, opponent has blackjack"
    elif u_score == 0:
        return "win with a Blackjack"
    elif u_score > 21:
        return "you went over, u lose"
    elif c_score >21:
        return "opponent went over, u won"
    elif u_score>c_score:
        return "u won"
    else:
        return "u lose"


def play_game():
    u_c=[]
    c_c=[]
    computer_score= -1
    user_score = -1
    g_o =False

    for _ in range(2):
        # n_c=[deal_card()]
        u_c.append(deal_card())
        c_c.append(deal_card())
    while not g_o:
        user_score=c_score(u_c)
        computer_score=c_score(c_c)
        print(f"your cards {u_c}, score {user_score}")
        print(f"com first card : {c_c[0]}")

        if user_score == 0 or computer_score == 0 or user_score>21:
            g_o=True
        else:
            u_s_d=input("type 'y' to get another card, type 'n' to pass")
            if u_s_d == "y":
                u_c.append(deal_card())
            else:
                g_o=True


    while c_c != 0 and c_c < 17:
        c_c.append(deal_card())
        c_c=c_score(c_c)

    print(f"your final hand {u_c}, final score {user_score}")
    print(f"computer final hand {c_c}, final score {c_c}")
    print(compare(user_score, computer_score))

while input("do u want to play again 'y' or 'n' ?  ") == "y":
    print("\n" * 20)
    play_game()






