import random
a=random.randint(1,100)

g=1
for i in range(100):
    n=int(input("Enter your guess:"))
    if(a>n):
        print("Enter higher number....")
        g+=1
        continue
    
    elif(a<n):
        print("Enter lower number....")
        g+=1
        continue
    else:
        print("You guessed it correctly....")
        g+=1
        break
print(f"You guessed the number {a} in {g} guesses.....................Thank you!!")

