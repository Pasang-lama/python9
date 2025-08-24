# loop => 
# for loop =>data structure list, tuple , set, range

# for x in range(1, 101, 1):
#     print(x)

# even 
# 10 , 9, 8, 7, 6 ------ 1


# def febonacci(n):
#     if n <= 1:
#         return n
#     else:
#         return febonacci(n - 1) + febonacci(n - 2)
    
# 0 1 1 2 3 5 8 13 21 34
    
# for x in range(1, 11, 1):
#     print(febonacci(x))


for x in range(1, 11,1):
    for y in range(1, 11):
        print(f"{x} * {y} = {x * y}")
    print("\n")
