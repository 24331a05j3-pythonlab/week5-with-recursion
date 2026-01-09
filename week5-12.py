def prime(n, i=1, c=0):
    if i > n:
        return c
    if n % i == 0:
        c += 1
    return prime(n, i + 1, c)

n = int(input("Enter a number: "))

if prime(n) == 2:
    print("Prime number")
else:
    print("Not a prime number")
