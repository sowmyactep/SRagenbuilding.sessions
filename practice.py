stud={
    "name":"soms", 
    "school":{"sname":"DS", "city":"bang"},
    "marks":[90,92,94]
}


print(stud["school"]["city"])
print(stud["marks"][1])
print(total:=stud["marks"][0]+stud["marks"][1]+stud["marks"][2])


menu = {"idli": 20, "dosa": 30, "vada": 25}
order=["idli", "vada"]
order.append("dosa")

print(menu[order[0]])
print(len(order))
print(menu.get("pizza", "Not in the menu"))
print(menu)