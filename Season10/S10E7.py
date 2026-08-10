#局部变量和全局变量

def fun(a,b):
    c=a+b
    return c

#print(a,c)  会报错
#这是局部变量

name="haha"#全局变量
def func(a):
    h=" ".join(("name",a))
    print(h)

func("mao")

def funct(a,b):
    global d
    d=a+b

funct(1,2)
funct(2,2)
print(d)