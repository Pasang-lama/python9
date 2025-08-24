import csv
head = ["S.N", "Name", "age", "gender"]
data = [
    [1, "ram", 18, "M"],
    [2, "shyam", 12, "M"],
    [3, "hari", 22, "M"],
    [4, "sita", 23, "F"],
    [5, "gita", 10, "F"],
    [6, "rita", 14, "F"],
    [7, "nita", 20, "F"],
]
file = open("user.csv", "w", newline="")
writer = csv.writer(file)
writer.writerow(head)
for i in data:
    writer.writerow(i)
file.close()



