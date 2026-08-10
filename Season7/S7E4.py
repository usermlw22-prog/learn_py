#获取字典视图

age={"lzq":99,"zyc":18,"gzz":20}

#使用keys方法获取字典中所有的键
print(age.keys())
print(type(age.keys))
a=list(age.keys())#将取出的keys转成一个列表形式
print(a,type(a))

print()

#使用values方法获取字典中的所有值
print(age.values())
print(type(age.values()))
print(list(age.values()))

print()

#使用items方法获取字典中的键值对
print(age.items())
print(type(age.items()))
print(list(age.items()))