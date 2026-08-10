#斐波那契数列计算

def fib(n):
    if n==1 or n==2 :
        return 1
    else :
        return fib(n-1)+fib(n-2)

print(fib(10)) 

for i in range (1,7):
    print(fib(i))