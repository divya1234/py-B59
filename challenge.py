option=input("select your choice (stone/paper/scissor) : ")
l = list()
l.append("stone")
l.append("paper")
l.append("scissor")
import random
cm = random.choice(l)
print("Your choice : ",option,"\nComputer's choice : ",cm)
if option == "stone":
    if cm == "paper":
        print("computer win the game....")
    elif cm == "scissor":
        print("you win the game...")
    else:
        print("Its a draw...")
elif option == "paper":
    if cm == "scissor":
        print("computer win the game....")
    elif cm == "stone":
        print("you win the game...")
    else:
        print("Its a draw...")
elif option == "scissor":
    if cm == "stone":
        print("computer win the game....")
    elif cm == "paper":
        print("you win the game...")
    else:
        print("Its a draw...")
else:
    print("Invalid choice..please try again")