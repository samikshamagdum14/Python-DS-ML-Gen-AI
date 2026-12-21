def Addition(No1,No2):
    Result = 0 
    Result = No1 + No2
    return Result

def Substraction(No1,No2):
    Result = 0
    Result = No1 - No2
    return Result

def Multiplication(No1,No2):
    Result = 0
    Result = No1 * No2
    return Result

def Division(NO1,No2):
    Result = 0
    Result = NO1/No2
    return Result

def main():
    value1 = int(input("Enter first number :"))
    value2 = int(input("enter second number :"))

    Ans = Addition(value1,value2)
    print("Addition is :",Ans)

    Ans = Substraction( value1,value2)
    print("Substraction is :",Ans)

    Ans = Multiplication(value1,value2)
    print("Multiplication is :",Ans)

    Ans = Division(value1,value2)
    print("Division is :",Ans)

if __name__ == "__main__":
    main()