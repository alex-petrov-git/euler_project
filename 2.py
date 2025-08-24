# By considering the terms in the Fibonacci sequence whose values do not exceed four million, find the sum of the even-valued terms.

res = 2
fib = [1, 2]

while fib[-1] + fib[-2] < 4e6:
    next = fib[-1] + fib[-2]
    fib.append(next)
    if next % 2 == 0:
        res +=next

print(res)