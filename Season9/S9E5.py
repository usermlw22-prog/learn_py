#字符串的劈分

a="hello world lets go"
b="hello,world,lets,go"

d=a.split() #默认从空格进行劈分
e=b.split(sep=",") #指定separator分隔符
f=b.split(sep=",",maxsplit=2) #指定最大分割次数，从左向右数次数

#输出为列表形式
print(d)
print(e)
print(f)

#rsplit的所有情况与split一样，只不过maxsplit时是从右向左
f=a.rsplit(maxsplit=2)
print(f)
