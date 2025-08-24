# recursive function => call itself to solve any problem
# recursive function is a function that call itself base case => 

# factorial of 5! => 5 * 4 * 3 * 2 * 1

# def factorial(n):
#     if n == 1:
#         return 1
#     else:
#         return n * factorial(n - 1)
    
# print(factorial(5))

# 5 * 4!
# 5 * 4 * 3!
# 5 * 4 * 3 * 2!
# 5 * 4 * 3 * 2 * 1

# print this pattern
# 0 1 1 2 3 5 8 13 21 34 

# if n <=1 :
#     return n

# else:
#     return fib() + fib(n-2)

# 0 => 0
# 1 => 1
# 2 => 1 =>(n -1 ) + ( n - 2) = 1 + 0 = 1
# 3 => 2 => (n -1 ) + ( n - 2) = 2 + 1 = 3 -------



def febonacci(n):
    if n <= 1:
        return n
    else:
        return febonacci(n - 1) + febonacci(n - 2)
    
# 0 1 1 2 3 5 8 13 21 34
    
print(febonacci(2))



