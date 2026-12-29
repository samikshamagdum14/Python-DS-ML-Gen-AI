from functools import reduce

Product_num =lambda X,Y : X*Y

Data = []

No = int(input("Enter the numbers:"))

for i in range(No):
    Data.append(int(input()))

Ans = reduce(Product_num,Data)

print("Accepted list of numbers:",Data)

print("Product of all Elements:",Ans)