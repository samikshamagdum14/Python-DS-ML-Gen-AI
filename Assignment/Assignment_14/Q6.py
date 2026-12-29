Check_Odd = lambda Y : True if Y % 2 != 0 else False

def main():

    Y = int(input("Enter the number:"))

    Ans = Check_Odd(Y)

    print("Odd number:",Ans)

if __name__ == "__main__":
    main()    
