Check_Even = lambda X :  True if (X % 2 == 0) else False

def main():
    X = int(input("Enter the number:"))

    Ans = Check_Even(X)

    print("Even number:",Ans)


if __name__ == "__main__":
    main()