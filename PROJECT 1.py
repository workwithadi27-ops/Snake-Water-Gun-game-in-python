import random
def game(a,b):
    if(a==b): print("it's a tie")

    elif a=="g" and b=="s" or \
        a=="s" and b=="w" or\
        a=="w" and b=="g": print("player 1 wins")

    else:print("Player 2 wins!")
    
    
   
def main():
    print("Welcome To The Game Of Snake, Water And Gun")
    print("Select Your Mode")
    print("Type: 1_VS_1 ->> FOR TO PLAY WITH YOUR FRIEND!")
    print("Type: 1_VS_ME ->> FOR TO PLAY WITH  ME!")

    x = input("please enter your mode: ").strip().upper()
    choices = ["s", "w", "g"]
    
    if(x=="1_VS_1"):
        
        print("s =snake, g = gun, w =water")
        
        p= input("player 1 choose your move").strip().lower()
        q= input("player 2 choose your move").strip().lower()
        
        if p in choices and q in choices: game(p,q) 
        else: print("wrong input. choose s, w or g")
    
    
    elif(x=="1_VS_ME"):
        
        print("s = snake, g = gun, w =water")
        
        p= input("player 1 choose your move").strip().lower()
        q= random.choice(["s", "g", "w"])
        
        if p in choices: game(p,q)
        else: print("wrong input. choose s, w or g")
    


if __name__ == "__main__":
    main()

