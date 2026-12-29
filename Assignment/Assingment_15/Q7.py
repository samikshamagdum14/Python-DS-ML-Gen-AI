def main():
    Data = []

    size =int(input("Enter no of string:"))
    print("Enter Words:")

    for i in range(size):
        Data.append(str(input()))

    Ans = list(filter(lambda X: len(X)>5,Data))

    print("Accepted list of string:",Data)

    print("list of string having length greater than 5 :",Ans)

if __name__ == "__main__":
    main()