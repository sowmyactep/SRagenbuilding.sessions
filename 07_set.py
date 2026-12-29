

entry = ["name", "age", "city", "name"]
print(entry)
new_entry = set(entry)
print(new_entry)


print(len(entry))
print(sorted(entry))

new_entry.update(["country", "state"])
new_entry.remove("age")
print(new_entry)
print(new_entry.discard("names"))

print("*************************************************")

Entries = {"name": "John", "age": 30, "city": "New York"}
print(Entries)
print(len(Entries))
print(Entries.keys())
print(Entries.values())
print(Entries.items())
print(Entries["age"])
Entries["age"] = 31
print(Entries)
Entries["country"]= "USA"
print(Entries)
print(Entries["age"])
Entries["PIN"] = ["12345", "67890"]
print(Entries)
print(Entries["PIN"][1])
print(Entries.get("city"))
print(list(Entries.keys()))

print("*************************************************")

stocks = {"rice": 10}
stocks.setdefault("wheat", 0)
print(stocks)

stocks["wheat"] += 5
print(stocks)

print("*************************************************")

contacts= {
        "name" : "John",
        "phone": [97654321,1234567890],
        "addr" : {
            "city": "New York",
            "pin":{1:777, 2:444},
            "tag": {"a":"hi", "b":"hello", "c":"bye"}
            }
        }

#print the last tag value from contacts
print(contacts["addr"]["tag"]["c"])

#add new list of dictionary to contacts and print
contacts["Hobbies"] = [{"dayhobby1":"reading", "dayhobby2":"swimming"}, {"evenhobby1":"writing" , "evenhobby2":"dancing"}]
print(contacts["Hobbies"])
print(contacts["Hobbies"][1]["evenhobby2"])

#length of contacts
print(len(contacts))
print(len(contacts["Hobbies"]))

#print second pin number
print(contacts["addr"]["pin"][2])

print("*************************************************")

dishes = ["idle", "dosa", "vada", "poori"]
prices = [10, 20, 30, 40]
print(dict(zip(dishes, prices)))
print(list(zip(dishes, prices)))
print(tuple(zip(dishes, prices)))
print(set(zip(dishes, prices)))
