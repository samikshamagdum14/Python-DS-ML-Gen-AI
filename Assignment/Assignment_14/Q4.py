Check_Minimum = lambda A ,B : A if A<B else B

def main():

    A = int(input("Enter first number:"))

    B = int(input("Enter second number:"))

    Result = Check_Minimum(A,B)

    print("Minimum number is :",Result)

if __name__ == "__main__":
    main()