print("Calculator")
num1=eval(input("Enter the num1:"))
num2=eval(input("Enter the num2:"))
op=input("Enter the operator to perform:")
if op=="+":
    print("The addition of the numbers is:",num1+num2)
elif op=="-":
    print("The Subtraction of the numbers is:",num1-num2)
elif op=="*":
    print("The Multiplication of the numbers is:",num1*num2)
elif op=="/":
    print("The Division of the numbers is:",num1/num2)
else:
    print("Invalid operator")
    
    
    
    
