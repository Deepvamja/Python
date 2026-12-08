import math

def is_prime(num):
    if num <= 1:
        return False
    for i in range(2, int(math.sqrt(num)) + 1):  # optimized by the checking till √n
        if num % i == 0:
            return False
    return True

n = 4   # first 5 prime numbers
prime_sum = 0   # sum of prime numbers
prime_counter = 0 # counter of prime numbers 
num = 2  # Start from the first prime number
while prime_counter < n:
    if is_prime(num):
        print(num)
        prime_sum += num
        prime_counter += 1 
    num += 1
print(f"The sum of the first {n} prime numbers is: {prime_sum}")