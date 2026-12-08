count = 0

def fib(n):
    global count
    count += 1

    if n == 0:
        return 0
    elif n == 1:
        return 1
    else:
        return fib(n-1) + fib(n-2)


result = []

for i in range(8):
    result.append(fib(i))

print(result)


count = 0
print("fib(4) =", fib(4))
print("Number of calls =", count)