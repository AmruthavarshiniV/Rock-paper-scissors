import random

#Rules for game

print("Winning rules of the Rock Paper Scissor Game are:\n")
print("Rock vs Paper-->Paper wins\nScissors vs Paper-->Scissors wins\nRock vs Scissors-->Rock wins\n")

while True:
    
    print("Enter your choice \n 1 - Rock\n2 - Paper\n3 - Scissors\n")

    #entering user choices
    
    choice=int(input("Enter your choice"))

    # Looping until user enters valid input
    while choice > 3 or choice < 1:
        choice = int(input('Enter a valid choice please ☺: '))

    if choice==1:
        choice_name="Rock"
    elif choice==2:
        choice_name="Paper"
    else :
        choice_name="Scissors"

    print("User choice is :",choice_name)
    print("Now it's Computer Turn....")

    #computer chooses randomly values
    
    comp_choice=random.randint(1,3)

    if comp_choice==1:
        comp_choice_name="Rock"
    elif comp_choice==2:
        comp_choice_name="Paper"
    else:
        comp_choice_name="Scissors"

    print("Computer choice is :",comp_choice_name)
    print(choice_name,"vs",comp_choice_name)

    #Determine the winner
    
    if choice==comp_choice:
        result="DRAW"
    elif (choice==1 and comp_choice==2) or (choice==2 and comp_choice==1) :
        result="Paper"
    elif (choice==2 and comp_choice==3) or (choice==3 and comp_choice==2) :
        result="Scissors"
    elif (choice==1 and comp_choice==3) or (choice==3 and comp_choice==1) :
        result="Rock"

        #print result

    if result=="DRAW":
            print("<=== It's a tie! ===>")

    elif result=="choice_name":
            print("<== User Wins! ==>")

    else:
            print("<==Computer Wins! ==>")

        #Ask if the user wants to play again

    print("Do you want to play again? (Y/N)")
    ans=input().lower()

    if ans=='n':
        break

print("Thanks for playing")
