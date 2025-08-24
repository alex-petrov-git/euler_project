# Find the largest palindrome made from the product of two 3-digit numbers

res = 0

def is_palindrome(n):
    n = str(n)
    for i in range(len(n)//2):
        if n[i] != n[-i-1]:
            return False
    return True

for i in range(999, 99, -1):
    for j in range(i, 99, -1):
        if is_palindrome(i*j) and i*j > res:
            res = i*j

print(res)