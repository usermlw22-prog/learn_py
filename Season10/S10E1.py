#函数

#定义函数使用def
#括号里传入形参
#return指定调用函数的返回值

def daobo(a,b):
    c=a*b
    d=[a,b,c]
    return d 

'''c=daobo(1,2)+1
print(c)
'''
#在函数调用时实参默认按顺序赋给形参
d=daobo(9,8)
#默认按顺序将9赋给第一个形参a,10赋给形参b

#当然也可以通过关键字参数进行传参
e=daobo(b=10,a=7)
print(e)