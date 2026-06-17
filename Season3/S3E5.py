#bool运算符
#有and,or,not,in,not in 

a,b=1,2
#and
print(a==1 and b==2)
print(a!=1 and b==2)
print(a==1 and b!=2)
print(a!=1 and b!=1)
#and运算只有在and两侧均为True时才会输出True，但凡有一边为False则全部为False

#or
print(a==1 or b==2)
print(a!=1 or b==2)
print(a==1 or b!=2)
print(a!=1 or b!=2)
#or运算只要or两侧有一个True则会输出True

#not
q,w=True,False
print(not q)
print(not w)
#取反

#in
a="zmjjkk"
print("z" in a)
print("a" in a)
print("z" not in a)
print("a" not in a)

lst=[1,2,3,4,4]
print(1 in lst)
print(1 not in lst)