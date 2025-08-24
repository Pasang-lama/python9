# data structure => list, tuple, set, range

# student1 = "sudip"
# student2 = "ram"
# student3 = "shyam"
# student4 = "hari"

# students = ["sudip", "ram", "shyam", "hari"]
            # 0        1        2        3

# for x in students:
#     print(x)

# data add => append
# data remove => pop
# data update => update

# students.append("gita")
# print(students)

# students.pop()
# print(students)

# students[0] = "sudip singh"
# print(students)

# print(len(students))



# add JOhn on 3rd index 
# take 5 different students name and marks and store on name and marks  list 
# and print on screen like ram = 60, shyam = 50
# homework 
    # 1. take an input from user and reversed it. e.g. Input: "hello" Output: "olleh"
    # 2. take an input from user and check the input is palindrome or not.
        # e.g Input: "madam" Output: "madam" is palindrome
    # key concept => string reverse, string slicing, and list conversion


# pasang

word = list("pasang")
# ['p', 'a', 's', 'a', 'n', 'g']
# ['g', 'n', 'a', 's', 'a', 'p']  change this into string
reverse = "".join(word[::-1])
print(reverse)


# append() => to add value in list
# pop() => to remove value from list
# insert() => to insert value in list
# len()  => to find length of list
# reverse() => to reverse list
# sort() => to sort list
# min() => to find min number from list
# max() => to find max number from list
# list() => to convert string into list
# join() => to join list into string
# remove() => to remove the first occurance of the value
# clear() => to clear the list
# cont() => to check the value is present in list or not
# sum() => to find sum of list






number_list = [1, 4, 6, 7, 8, 34, 23, 45, 67, 89]

# find max number from list,
# find min number from list, 
# sort in ascending order,
# and sort in descending order

print(max(number_list))
print(min(number_list))



new_number = []
length = int(input("Enter the length of list: "))
for x in range(length):
    value = int(input(f"Enter a number {x + 1} : "))
    new_number.append(value)

print(new_number)
 