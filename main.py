# 1. Compute the Factorial of a number N. F act(N) = N × (N − 1) · · · 1.
def factorial(n):
    if n == 1: return 1
    else:
        return n * factorial(n - 1)

# print(factorial(6))

# 2. Compute the sum of natural numbers until N.
def sum_of_natural(n):
    if n == 1: return 1
    else:
        return n + sum_of_natural(n - 1)

# print(sum_of_natural(5))

# 3. Write a function for mutliply(a, b), where a and b are both positive
# integers, but you can only use the + or − operators.
def multiply(a, b):
    if a == 1: return b
    else:
        return b + multiply(a - 1, b)
   
# print(multiply(6, 3))
 
# 4. In the lecture, we discussed a method to raise a double to an
# integer power. In this question, write a recursive function that
# allows raising to a negative integer power as well.
def power(base, int_power):
    if int_power > 0: 
        calc_base = base
        next_power = int_power - 1
    elif int_power < 0:
        calc_base = 1 / base
        next_power = int_power + 1
        
    if abs(int_power) == 1: return calc_base
    else:
        return calc_base * power(base, next_power)

# print(power(3, 3))

# 5. Find Greatest Common Divisor (GCD) of 2 numbers using recursion.
def gcd(x, y):
    print(x, y)
    if x == 0: return y
    if y == 0: return x
    
    if x > y: return gcd(x % y, y)
    else: return gcd(x, y % x)

# print(gcd(5, 45)) 

# 6. Write a recursive function to reverse a string. Write a recursive
# function to reverse the words in a string, i.e., ”cat is running”
# becomes ”running is cat”.
def reverse_string(str):
    split_string = str.split()
    if len(split_string) <= 1:
        return str
    else:
        return split_string[-1] + " " + reverse_string((" ").join(split_string[:-1]))
    
# print(reverse_string("cat is running"))