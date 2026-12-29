from functools import reduce

Minimum_number = lambda a,b : a if a<b else b

Data = []

X =int(input("Enter no of elements:"))

for no in range(X):
    Data.append(int(input()))

Result =reduce(Minimum_number,Data)

print("Accepted list of numbers:",Data)

print("Minimum Element:",Result)