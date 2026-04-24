all_days = []

while True:
    numCustomers = int(input())
    if numCustomers == 0:
        break

    ordersDict = {}

    for _ in range(numCustomers):
        customerOrder = input()
        parts = customerOrder.split()
        
        # split order
        name = parts[0]
        order = parts[1:]
        
        # check if order has already been listed
        for item in order:
            if item in ordersDict:
                ordersDict[item].append(name)
            else: 
                ordersDict[item] = [name]

    all_days.append(ordersDict)

    for menu_item in sorted(ordersDict.keys()):
        names = sorted(ordersDict[menu_item])
        print(menu_item, " ".join(names))
    print()



