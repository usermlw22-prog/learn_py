#字符串的常用操作

a="gzzlzqzyc"

#字符串可以看作是关于字符的列表

#因此可以使用索引来取出字符串对应位置的值
print(a[0],a[7])

#获取字符串中指定值的索引
#可以使用index和find方法

print(a.index("l"))
print(a.find("l"))

#当寻找的字符在字符串中有重叠的时候
print(a.index("z"))
print(a.find("z"))
#会默认返回字符串的一次出现的索引

#当然，可以使用index和find后面的指定索引范围功能
print(a.index("z",3,5))#遵循左闭右开
print(a.find("z",3,5))

#可以使用rindex和rfind从后往前查询
print(a.rindex("z"))
print(a.rfind("z"))

#find方法和index方法的区别在于当查询的元素不存在的时候后者会报错而前者会输出-1
#print(a.index("k"))
print(a.find("k"))
#rfind和rindex同理

