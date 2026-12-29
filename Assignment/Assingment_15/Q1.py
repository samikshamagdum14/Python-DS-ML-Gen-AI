Squares_list = lambda X : X ** 2

Data = []

size = int(input("Enter no of elements:"))

for no in range(size):
    Data.append(int(input()))

Ans = list(map(Squares_list,Data))

print("Accepted list of numbers:",Data)

print("List of squares:",Ans)
