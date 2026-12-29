Divison = lambda X : True if X % 5 == 0 else False


def main():

    X = int(input("Enter the number:"))

    Ans = Divison(X)

    print("Divisible by 5:",Ans)

if __name__ == "__main__":
    main()