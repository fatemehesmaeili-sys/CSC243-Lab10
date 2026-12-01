stock = {}
n = int(input())
for i in range(n):
    item = input()
    stock[item] = int(input())
m = int(input())
for i in range(m):
    item = input()
    qty = int(input())
    if item in stock:
        stock[item] += qty
    else:
        stock[item] = qty
for item in stock:
    print(item, stock[item])
