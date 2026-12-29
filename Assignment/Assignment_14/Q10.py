Large_Number = lambda X , Y , Z : X if (X>Y and X>Z)  else Y if( Y>Z and Y>X) else Z

X = int(input("Enter first number :"))
Y = int(input("Enter second number :"))
Z = int(input("Enter third number :"))

Ans = Large_Number(X,Y,Z)
print("Largest number is :",Ans)