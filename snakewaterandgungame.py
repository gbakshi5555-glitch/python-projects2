import random
computer= random.choice([-1, 0, 1])
youinp=input("enter your choice: ")
youdict={ "snake": -1,"water": 0,"gun": 1}
dict={ 1:"gun", 0:"water", -1:"snake"}
you=youdict[youinp]
print(f"you entered {dict[you]} and computer choose {dict[computer]}")
if(you==computer):
    print("its a draw")
else:
    if(you==-1 and computer==0):
        print("you win ")
    elif(you==-1 and computer==1):
        print("you lose ")
    elif(you==1 and computer==0):
        print("you lose ")
    elif(you==1 and computer==-1):
        print("you win ")
    elif(you==0 and computer==1):
        print("you win ")
    elif(you==0 and computer==-1):
        print("you lose ")

print("thanks for playing the game i hope you had a great time")
        
    


     
