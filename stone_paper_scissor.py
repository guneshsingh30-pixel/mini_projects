import random
print("\n*******WELCOME TO THE GAME*******\nEnter st for stone\nEnter sc for scissor\nEnter p for paper")
c=random.choice([1,0,-1])
u=input("Enter your choice:")
dic={"st":1,"p":0,"sc":-1}
uno=dic[u]
rev_dict={1:"stone",0:"paper",-1:"scissor"}
print(f"You chose {rev_dict[uno]}\nComputer chose {rev_dict[c]}")
if (c==uno):
    print("its a draw")
else:
    if(c==0 and uno==1):
        print("Computer won")
    elif(c==0 and uno==-1):
        print("you won")
    elif(c==1 and uno==-1):
        print("computer won")
    elif(c==1 and uno==0):
        print("you won")
    elif(c==-1 and uno==0):
        print("computer won")
    elif(c==-1 and uno==1):
        print("you won")
    else:
        print("INVALID INPUT")
    