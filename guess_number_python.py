import random
n=random.randint(1,100)
a=-1
guess=0
while(a!=n):
    a=int(input("Guess the no:"))
    guess+=1
    if(a>n):
        print(f"enter lower number then {a} please")
    else:
        print(f"enter higher number than  {a}  please")   
print(f"you guess is correct on {guess} guess ")        
