import random
target=random.randint(1,100)
choosen=-1
guesses=1
while(choosen!=target):
    a=int(input("Guess the no:"))
    
    if(choosen>target):
        print(f"enter lower number then {a} please")
        guesses+=1
    elif(choosen<target):
        print(f"enter higher number than  {a}  please")
        guesses+=1
print(f"you guess is correct on {guesses} guess ")        
