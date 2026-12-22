def add(a,b):
    return a+b
def sub(a,b):
    return a-b
def mul(a,b):
    return a*b
def div(a,b):
    if b == 0:
        return "Error: due to zero division"
    return a/b
def power(a,b):
    return a**b
def cal():
    while True:
        print("===== SIMPLE CALCULATOR =======")
        print("1. ADD ,2. SUBTRACT ,3. MULTIPLICATION, 4. DIVISION , 5. POWER..")
        print("Enter a value to perform operation : ")
        n = int(input())
        if n == 0 :
            print("BYE")
            break
        
        if n not in [1,2,3,4,5]:
            print("invalid choice re-enter:")
            continue
        
        a = float(input("Enter first value : "))
        b = float(input("Enter second value : "))
        
        if n == 1:
            print("Result is :",add(a,b))
        elif n == 2:
            print("Result is : ", sub(a,b))
        elif n == 3:
            print("Result is : ",mul(a,b))
        elif n == 4:
            print("Result is : ",div(a,b))
        elif n == 5:
            print("Result is : ",power(a,b))
cal()
    