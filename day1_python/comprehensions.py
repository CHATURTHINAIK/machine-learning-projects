squares = []

for i in range(11):
    squares.append(i**2)

print(f"Squares list: {squares}")

squares = {}

for i in range(11):
    squares[i] = i**2

print(f"Squares dictionary: {squares}")

a,b = 0,1
n=0
fibo = []

while n < 10:
    fibo.append(a)
    a, b = b, a+b
    n+=1

print(f"Fibonacci series: {fibo}")