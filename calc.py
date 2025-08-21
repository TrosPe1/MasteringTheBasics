'''SIMPLE CALCULATOR'''

#first creating the functions for the calculations
def add(x,y):
    return x+y

def sub(x,y):
    return x-y

def mul(x,y):
    return x*y

def div(x,y):
    if y == 0:
        return "You can't divide by 0"
    return x/y

#now creating the functions for the 2 numbers of the calculations
def nums1():
    while True:
        num1 = input("Write the first number of the action ")
        try:
            return float(num1)
        except:
            print("Please type a valid number!")

def nums2():
    while True:
        num2 = input("Write the second number of the action ")
        try:
            return float(num2)
        except:
            print("Please type a valid number!")

#main function with all logic
def main():

    print("Hello, Welcome to the Ultimate Calculator!")

    while True:
        action_inp = input("Type what action would you like to use? add, sub, mul or div? ")

        x = nums1()
        y = nums2()       
        
        #finding the calculation that the user entered
        if action_inp.lower() == "add":
            result = add(x,y)
        
        elif action_inp.lower() == "sub":
            result = sub(x,y)

        elif action_inp.lower() == "mul":
            result = mul(x,y)
        
        elif action_inp.lower() == "div":
            result = div(x,y)
        
        else:
            print("Type a valid calculation as instructed!")
            continue

        print(f"Result = {result}")

        next_action = input("Type anything to end the calculator, or if you want to start a new calculation -> type 'start': ")
        
        #finding the next action of the user!
        if next_action == "start":
            continue
        else:
            break
    
main()