import random
print("\n*******WELCOME TO THE GAME*******\nEnter st for stone\nEnter sc for scissor\nEnter p for paper")
c=random.choice([1,0,-1])
u=input("Enter your choice:")
dict={"st":1,"p":0,"sc":-1}
uno=dict[u]
rev_dict={1:"stone",0:"paper",-1:"scissor"}
print(f"You chose {rev_dict[uno]}\nComputer chose {rev_dict[c]}")
if (c==uno):
    print("its a draw")
elif
(
    (uno == 1 and c == -1) or 
     (uno == 0 and c == 1) or 
     (uno == -1 and c == 0)
):
    print("You win!")
else:
    print(" Computer wins")
    
