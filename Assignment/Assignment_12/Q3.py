def Addition(No1,No2):
    Result = 0 
    Result = No1 + No2
    return Result

def Substraction(No1,No2):
    Result = 0 
    Result = No1 - No2
    return Result

def Multiplicaton(No1,No2):
    Result = 0 
    Result = No1 * No2
    return Result

def Division(No1,No2):
    Result = 0 
    Result = No1/No2
    return Result

def main():
    No1 = int(input("Enter first number:" ))
    No2 = int(input("Enter second number:"))

    Ans = Addition(No1,No2)
    print("Addition is :",Ans)

    Ans =Substraction(No1,No2)
    print("Substraction is :",Ans)

    Ans = Multiplicaton(No1,No2)
    print("Multiplication is :",Ans)

    Ans = Division(No1,No2)
    print("Division is :",Ans)


if __name__ == "__main__":
    main()