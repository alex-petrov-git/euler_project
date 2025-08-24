"""
What is the 10001st prime number
"""

def check_prime(n):
    if n > 1:
        for i in range(2, (n//2)+1):
            if (n % i) == 0:
                return False
        return True
    else:
        return False

i = 0
n = 1
while i != 10001:
    n += 1
    if check_prime(n):
        i += 1

print(n)
