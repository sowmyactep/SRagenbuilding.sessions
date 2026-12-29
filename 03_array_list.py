fruits_animals = ["apple" , "banana", "mangao", 1, 2, 3]

print(type(fruits_animals[4]))
print(fruits_animals[0:3])
print(fruits_animals[3:5])
print(fruits_animals[0:5:2])
print(fruits_animals[::2])
print(fruits_animals[::-1])
print(fruits_animals[0:5:3])
print(f"{fruits_animals[2]}{fruits_animals[3]}")
print(len(fruits_animals))
print("cherry" in fruits_animals)


morning=["idli", "dosa"]
evening=["poori", "vada"]

all_day=morning+evening
print(all_day)

morning.extend(evening)
print(morning)

print(morning.index("vada"))
print([morning[1]]*3)
print(morning)

morning.clear()
print(morning)