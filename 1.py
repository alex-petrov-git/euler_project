# Find the sum of all the multiples of 3 or 5 below 1000

res = 0
multiples = []

for n in range(1000):
    if n % 5 == 0 or n % 3 == 0:
        res += n
        multiples.append(n)

print(res)
print(multiples)