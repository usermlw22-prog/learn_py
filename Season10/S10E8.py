def b(a):
    if a-1==0:
        return 1
    else :
        c=a*b(a-1)
        return c

print(b(6))