# What is the largest prime factor of the number 600851475143

k = 600851475143

res = k

def check_prime(n):
    if n > 1:
        for i in range(2, (n//2)+1):
            if (n % i) == 0:
                return False
        return True
    else:
        return False

b = k
i = 1
while i < b:
    if k % i == 0:
        b = int(k / i)
        if check_prime(b):
            res = b
            break
        if check_prime(i):
            res = i
    i += 1
        

print(res)