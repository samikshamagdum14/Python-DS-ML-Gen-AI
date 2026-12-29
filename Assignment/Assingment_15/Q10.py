def main():
    Data = []

    X = int(input("Enter no of elements:"))

    for no in range(X):
        Data.append(int(input()))

    Ans = len(list(filter(lambda a :a % 2 == 0,Data)))


    print("Accepted list of numbers:",Data)

    print("Count of even numbers:",Ans)


if __name__ == "__main__":
    main()

