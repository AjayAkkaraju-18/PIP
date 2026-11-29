# packages and modules


# stock = [15, 0, 25, 8, 0, 12, 5]
# print(stock[2])
# new_stock = []
# for i in range(len(stock)):
#     if stock[i] == 0:
#         print("Item", i, "is out of stock")
#         stock.pop(i)
#     else:
#         new_stock.append(stock[i])
# print("Items in stock:", new_stock)
stock = [15, 0, 25, 8, 0, 12, 5]

new_stock = []

for i in range(len(stock)):
    if stock[i] == 0:
        print("Item", i+1, "is out of stock")
    else:
        new_stock.append(stock[i])

print("Items in stock:", new_stock)