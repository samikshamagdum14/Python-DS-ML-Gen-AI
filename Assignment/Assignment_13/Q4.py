def to_binary(n):
    if n > 1:
        to_binary(n // 2)
    print(n % 2, end="")

n = int(input("Enter a number: "))
if n < 0:
    print("-", end="")
    n = -n
to_binary(n)
print()