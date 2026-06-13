import sys
import random
from enum import Enum
def rps():
        class RPS(Enum):
            ROCK=1
            PAPER=2
            SCISSOR=3
        playagain= True
        while playagain:
            player_choice=input("Enter 1 for Rock\n2 for Paper\nor 3 for Scissor\n")
            computer_choice = random.choice("123")
            player=int(player_choice)
            computer=int(computer_choice)
            if player not in [1,2,3]:
            #    sys.exit("please you should enter 1,2 or 3")
                 return rps()
            
            print("you have chose "+ str(RPS(player)).replace("RPS.",""))
            print("computer have chose "+ str(RPS(computer)).replace("RPS.",""))
            if player==1 and computer==2:
               print("You win!")
            elif player==3 and computer==2:
                print("you  win")
            elif player==1 and computer==3:
                print("you win")  
            elif player==computer:
                print("its a Tie game") 
            else:
                print("computer wins")
                
                
            print("Playagain\n")
            while True:
                playagain=input("Enter Y for Yes or Q to Quit\n")
                if playagain.lower() not in ["y","q"]:
                   continue
                else:
                    break
            if playagain.lower()=="y":
               return rps()
            else:
                sys.exit("Bye...thank you for playing")
rps()               




