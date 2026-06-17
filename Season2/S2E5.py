#类型转换

#不同类型无法相加
name="rick"
age=1314
#print(name+"is"+age)
#这个会报错
#只有str类型可以相加
print(name+"is"+str(age))

print("-----------------------------")

#所有数据类型均可变成str类型
a=1
b=1.1
c=False
print(type(a),type(b),type(c))
a=str(a)
b=str(b)
c=str(c)
print(type(a),type(b),type(c))


print("-----------------------------")

#不是所有数据都可以转化成int类型
d="123"
e=98.7
f="98.7"
g=True
h="hello"

d=int(d)#int()可以把字符整数串直接转成int
print(d)

e=int(e)#int()会把浮点数的小数部分舍去，只保留整数部分
print(e)

#f=int(f)
#print(f)
#这个会报错，因为字符浮点串无法被int()转化

g=int(g)#布尔值会直接被转花成对应的0或1
print(g)

#h=int(h)
#print(h)
#这个会报错因为字符串无法被转化成int类型

print("-----------------------------")

#只有纯字符无法转成float
h="989.7"
i="93"
j=True
k=93
l="hahh"

h=float(h)
print(h)

i=float(i)#整数和整数字符串在float()后都会后面加一个.0
print(i)

k=float(k)
print(k)

j=float(j)
print(j)

#l=float(l)
#print(l)
#这个会报错，因为纯字符串无法转化成