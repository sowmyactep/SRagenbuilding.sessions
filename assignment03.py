
expenses = [120, 450, 80, 300, 60, 900, 150]
days = ("Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun")

#How many days of expenses there are.
print(len(expenses))

#The total spent in the week
print(sum(expenses))

#he biggest and the smallest expense, on one line
print(max(expenses), min(expenses))

#The average spend per day, rounded to 2 decimals
print(round(sum(expenses)/len(expenses), 2))

#The day the biggest expense happened
print(days[expenses.index(max(expenses))])

#Now make these changes to the list, then print it:
#Add 200 at the end (a new expense)
#Remove 60 (it was a mistake)
#Change the first expense to 100
list_of_expenses = list(expenses)
list_of_expenses.append(200)
list_of_expenses.remove(60)
list_of_expenses[0]=100
print(list_of_expenses)

#The expenses sorted from smallest to largest
print(sorted(list_of_expenses))

#The top 3 biggest expenses
print(sorted(list_of_expenses, reverse=True)[:3])

#The first 3 expenses in the list.
print(list_of_expenses[:3])

#You can't change a tuple, so make a new days tuple with "Holiday" added at the end, and print it.
new_days = days + ("Holiday",)
print(new_days)

#how many different items are in this list, with repeats removed?
items = ["milk", "eggs", "bread", "milk", "eggs"]
print(len(set(items)))


