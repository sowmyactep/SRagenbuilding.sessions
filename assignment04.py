stock = {"rice": 25, "dal": 10, "sugar": 8, "oil": 12}
price = {"rice": 62, "dal": 145, "sugar": 45, "oil": 180}

 
#How many kg of dal are in stock.
print(stock["dal"])

#Make these changes, then print the stock dictionary:
#A new item arrived: 15 kg of tea, at Rs 120 per kg. Add it to both dictionaries.
#3 kg of sugar was sold, so reduce the sugar stock by 3.
#The shop stopped selling oil. Remove it from both dictionaries.
stock["tea"] = 15
price["tea"] = 120
stock["sugar"]-= 3
del stock["oil"]
del price["oil"]
print(stock)

#Ask the stock for "ghee" safely, so the program doesn't crash. It should print:
print(stock.get("ghee", "Not in stock"))

#The item names in A to Z order.
print(sorted(stock))

#The total kg of all items in stock.
print(sum(stock.values()))

#How many different items the shop sells now
print(len(stock))

#7. The value of the rice stock: kg of rice x price of rice. Print it as: 
#Rice stock value: Rs 155
print(f"The Value of rick stock: Rs {stock['rice'] * price['rice']}")

shop = {
"name": "Cauvery Kirana",
"owner": {"name": "Manjunath", "phone": "98000 00001"},
"open_days": ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat"],
}

#The owner's name
print(shop["owner"]["name"])

#The last day in open_days 
print(shop["open_days"][-1])

#How many days the shop is open.
print(len(shop["open_days"]))

#The shop starts opening on Sundays. Add "Sun" to open_days , then print the list
shop["open_days"].append("Sun")
print(shop["open_days"])
