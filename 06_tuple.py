birthday = (25, "Nov", 1990)
print(birthday[0])
print(len(birthday))

day, month, year = birthday
print(day)
print(month)
print(year)
print("*****************************************")

route = ("Limerick", "Cork", "Dublin", "Galway")
print(route[0])

print(route[1:3])
route = route + ("Belfast",)
print(route)

route = ("Mayo",) + route
print(route)

route = route[:2] + ("Kerry",) + route[2:]
print(route)

print(type(route))
stops = list(route)
print(type(stops))
stops.append("Waterford")
print(stops)

stops.insert(2, "Clare")
print(stops)

stops.remove("Dublin")
print(stops)

stops[2] = "Tipperary"
print(stops)
print(route)

route = tuple(stops)
print(route)