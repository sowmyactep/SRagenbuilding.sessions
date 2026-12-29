marks = [72, 45, 88, 45, 64]

print("Marks before sorting: ", marks)

print("Sum of marks: ", sum(marks))
print("Minimum mark: ", min(marks))
print("Maximum mark: ", max(marks)) 
print(marks.count(45))
print(sorted(marks))
marks.sort()
print("Marks after sorting: ", marks)   
marks.sort(reverse=True)
print("Marks after reversing: ", marks)
