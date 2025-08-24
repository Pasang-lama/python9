import csv

with open("user.csv") as f:
    reader = csv.reader(f)
    for row in reader:
        print(row)

# find age <=18 name  only 