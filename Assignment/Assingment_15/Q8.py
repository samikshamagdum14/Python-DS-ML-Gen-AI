Division = lambda X  : X % 3 == 0 and X % 5 == 0

Data = []

size = int(input("Enter no of Elements:"))

print ("Enter the numbers:")

for no in range(size):
    Data.append(int(input()))

Ans = list(filter(Division,Data))

print("Accepted list of number:",Data)

print("Divisible by 3 and 5:",Ans)