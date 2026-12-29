Check_Maximum = lambda X,Y :X if X>Y else Y

def main():

    X = int(input("Enter first number:"))
    Y = int(input("Enter second number:"))

    Ans = Check_Maximum(X,Y)


    print("Maximum number is :",Ans)

if __name__ == "__main__":
    main()