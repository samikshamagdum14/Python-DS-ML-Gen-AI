Check_Even_Numbers = lambda No : No % 2 == 0

Data = []

size = int(input("Enter no of elements:"))

for No in range(size):
    Data.append(int(input()))

Result = list(filter(Check_Even_Numbers,Data)) 

print("Accepted list of numbers:",Data)

print("List of Even numbers:",Result)