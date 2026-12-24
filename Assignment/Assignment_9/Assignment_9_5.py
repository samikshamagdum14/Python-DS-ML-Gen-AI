def divisibility(No):
    print("Input:",No)
    if No%3==0 and No%5==0:
        print("Output: Divisible by 3 and 5")
    else:
        print("Output: Not Divisible by 3 and 5")

No =int(input("Enter value:"))
Result = divisibility(No)