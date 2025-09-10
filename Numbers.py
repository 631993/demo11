
# finding real number exponentiation using recursion
def power(x, n):
    if n == 0:
        return 1
    elif n < 0:
        return 1 / power(x, -n)
    elif n % 2 == 0:
        half_power = power(x, n // 2)
        return half_power * half_power
    else:
        return x * power(x, n - 1)  
print(power(6, 3))
print(power(4, -3))     
print(power(2, 0))
print(power(9, 4))  
print(power(3, -4))
print(power(7, 5))