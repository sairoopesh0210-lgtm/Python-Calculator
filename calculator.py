#simple calculator
operator = input("enter the operator(+ - * / ): ")
num_1 = float(input("enter the first number: "))
num_2 = float(input("enter the second number: "))

if operator == '+':
    print("the sum is: ", num_1+num_2)
elif operator == '-':
    print("the difference is : ", num_1 - num_2)
elif operator == '*':
    print("the product is: ",num_1*num_2)
elif operator == '/':
    print ("the quotient is: ",num_1/num_2)
else:
    print("invalid operator")