shopping = ["milk", "bread"]
print(shopping)

shopping.append("butter")
print(shopping)

shopping.insert(1, "eggs")
print(shopping)

shopping[1] = "cheese"
print(shopping)

shopping.remove("bread")
print(shopping)

last_item= shopping.pop()
print(last_item)
print(shopping)


my_list = ["rice", "dal"]

same_list = my_list
same_list.append("salt")
print("My list: ", my_list)
print("Same list: ", same_list)

my_copy = my_list.copy()
my_copy.append("sugar")
print("my_copy: ", my_copy)