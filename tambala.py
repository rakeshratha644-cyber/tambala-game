
import random
def players(n):
    play=[]
    for i in range(0,n):
        player1 = list(map(int, input(f"Player-{i}: Enter 5 numbers : ").split()))
        play.append(player1)
    return play
while True:
    

    
    n=int(input("Enter the number of players wants to play:"))
    play=players(n)

    
    random_numbers = random.sample(range(1, 10), 5)
    print("\nRandom numbers are:", random_numbers)
    
    a
    for i in range(len(play)):
        flag=0
        for j in range(0,5):
            if play[i][j] in random_numbers:  
              flag=flag+1
        if flag==5:
            print("player",i+1,"wins")
        else:
            print("player",i+1,"not wins")
        
        
        
    n=input("you want to play again")
    if n!='yes':
        print("thanks for playing")
        break