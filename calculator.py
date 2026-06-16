a = int(input("enter your first number: "))
b = int(input("enter your second number: "))

ask = input("enter operation to be performed: ")

if ask == "addition" or ask == "+":
    print(f"sum is equal to: {a+b} ")

elif ask == "subtraction" or ask == "-":
    print(f"difference is equal to: {a-b}")

elif ask == "multipy" or ask == "X":
    print(f"product is equal to: {a*b}")

 
elif ask == "divide" or ask == "/":
    print(f"answer is equal to: {a/b}")   

elif ask == "remainder" or ask == "%":
    print(f"remainder is equal to: {a % b}")

else: 
    print("invalid") 
