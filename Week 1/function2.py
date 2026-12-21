def multiplication(No1,No2):
    Result = 0
    Result = No1 * No2
    return Result

def main():
    No1 = int(input("Enter first number :"))

    No2 = int (input("Enter second number :"))

    Ans =multiplication( No1,No2)

    print("multiplication is :",Ans)

if __name__ == "__main__":
    main()