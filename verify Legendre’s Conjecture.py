import sympy
n = 10
primes = list(sympy.primerange(n*n, (n+1)*(n+1)))
print("Primes in the range", n*n, "and" ,(n+1)*(n+1), "are:")
for p in primes:
    print(p)