def division(No1,No2):
    Result = 0
    Result = No1 / No2 
    return Result

def main():
    No1 = int(input("Enter the number :"))
    No2 = int(input("Enter the number :"))

    Ans = division(No1,No2)
    print("division is :",Ans)

if __name__ == "__main__":
    main()