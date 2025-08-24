"""
(Least common multiple)

2520 is the smallest number that can be divided
by each of the numbers from 1 to 10 without any remainder.

What is the smallest positive number that is evenly
divisible by all the numbers from 1 to 20?
"""

from math import gcd

def lcm(a, b):
    return a * b // gcd(a, b)

result = 1
for i in range(1, 21):
    result = lcm(result, i)

print(result)
