from functools import reduce

Data = []

X = int(input("Enter no of elements:"))

for  i in range(X):
    Data.append(int(input()))

sum = reduce(lambda X,Y:X+Y,Data)

print("Accepted list of numbers:",Data)

print("Addition of all elements:",sum)