from os.path import defpath

import p1_random as p1
rng = p1.P1Random()
menu='''\n1. Get another card
2. Hold hand
3. Print statistics
4. Exit
'''

wins_p=0
wins_d=0
num_games=0
p_card=0
dealer_card=0
ties=0
p_hand=0
choice=0
progress=True

def assign_card(p_card):
    if p_card == 1:
        print("")
        print("Your card is a ACE!")
    elif p_card == 11:
        print("")
        print("Your card is a JACK!")
    elif p_card == 12:
        print("")
        print("Your card is a QUEEN!")
    elif p_card == 13:
        print("")
        print("Your card is a KING!")

    else:
        print (f"\nYour card is a {p_card}!")

fast=True
while progress:
    num_games+=1
    print(f"\nSTART GAME #{num_games}")
    p_hand=0
    d_card=0
    if p_hand==0:
        p_card=rng.next_int(13)+1
        if p_card > 10:
            p_hand += 10
        else:
            p_hand += p_card
        assign_card(p_card)
        print(f"Your hand is: {p_hand}")


    while True:
        print(menu)
        choice=input("\nChoose an option: ")
        if choice == '1':
            p_card = rng.next_int(13) + 1
            assign_card(p_card)
            if p_card > 10:
                p_hand+= 10
            else:
                p_hand+= p_card
            print(f"Your hand is: {p_hand}")


            if p_hand == 21:
                print("BLACKJACK! You win!")
                p_card,p_hand,dealer_card,choice=0,0,0,0
                wins_p+=1
                break
            elif p_hand == 21:
                print("You exceeded 21! You lose!")
                p_card, p_hand, dealer_card, choice = 0, 0, 0, 0
                break

        elif choice == '2':
            dealer_card = rng.next_int(11)+16
            print(f"\nDealer's hand: {dealer_card}")
            print(f"\nYour hand is: {p_hand}")
            if (p_hand<dealer_card) and (dealer_card<=21):
                print(f"Dealer wins!")
                p_card, p_hand, dealer_card, choice = 0, 0, 0, 0
                wins_d+=1
                break
            elif (p_hand>dealer_card) and (p_hand<=21):
                print(f"\nYou win!")
                p_card, p_hand, dealer_card, choice = 0, 0, 0, 0
                wins_p+=1
                break
            elif p_hand == dealer_card:
                print("It's a tie! No one wins!")
                p_card, p_hand, dealer_card, choice = 0, 0, 0, 0
                ties+=1
                break
            else:
                print("You win!")
                p_card, p_hand, dealer_card, choice = 0, 0, 0, 0
                wins_p += 1
                break

        elif choice=='3':

            percentage=(wins_p/(num_games-1))*100
            print(f'''Number of Player wins: {wins_p}
Number of Dealer wins: {wins_d}
Number of tie games: {ties}
Total # of games played is: {num_games-1}
Percentage of Player wins: {percentage:.1f}%''')
        elif choice=='4':
            print(" ")
            progress=False
            break
        else:
            print("\nInvalid input!")
            print("Please enter an integer value between 1 and 4.")

