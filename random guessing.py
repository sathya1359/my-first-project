import random
n = random.randint(1,100)
print("WELCOME TO NUMBER GUESSING GAME! ")
print("GUESS NUMBER BETWEEN 1 and 100")
a =0
while True:
    
    g = int(input("Enter your guess:"))

    if g == 0:
        print("OKAY!")
        break
    a=a+1
    
    if g == n:
        print("Congrats correctly gussed ")
    elif  g<n:
        print("TOO low ! TRY AGAIN")
    else:
        print("TOO high ! TRY AGAIN")
    
print("NO of times is :",a)   
print("GAME OVER ")