def is_power_of_two(n):
    # base cases: what about 1? what about 0 or less? what about odd numbers?
    if n == 1:
        return True
    if n <= 0 or n % 2 != 0:
        return False
    # smaller step: is n // 2 a power of two?
    return is_power_of_two(n // 2)


print(is_power_of_two(1))  
print(is_power_of_two(16))  
print(is_power_of_two(3))   
