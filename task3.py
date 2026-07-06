# Stock Tracker

price = {"Rice": 180, "tomato": 250, "oil": 140}


total = 0

print("Stock Tracker Program")

while True:
    name = input("enter stock name or done: ")

    if name == "done":
        break

    if name in price:
        num = int(input("enter quantity: "))
        cost = price[name] * num
        total = total + cost
        print("you bought", num, name, "for", cost)
    else:
        print("no such stock")

print("Total money spent =", total)

save = input("save this to file? yes or no: ")
if save == "yes":
    file = open("stocks.txt", "w")
    file.write("total spent = " + str(total))
    file.close()
    print("saved")