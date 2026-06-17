#bool值的True或False

#bool值为False的那些对象
a=bool(False)
b=bool(0)
c=bool(0.0)
d=bool(None)
e=bool("")
f=bool([])
g=bool(list())
h=bool(())
i=bool(tuple())
j=bool({})
k=bool(dict())
l=bool(set())
print(a,b,c,d,e,f,g,h,i,j,k,l)
#简而言之，任何形式的0(0,0.0,False)和空(None,空字符串，列表等等)

#其他对象的值均为True
print(bool(9))
print(bool([1]))