"""
There exists exactly one Pythagorean triplet for which a + b + c = 1000
Find the product abc
"""

for c in reversed(range(500)):
    for b in reversed(range(c)):
        for a in reversed(range(b)):
            if a + b + c == 1000:
                if a**2 + b**2 == c**2:
                    print(a*b*c)
                    break