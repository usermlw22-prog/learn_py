#列表的切片操作
lst=[1,2,3,4,5,6,7,8]

lst2=lst[1:5]
print(lst2)

#列表的切片操作是在一个已有列表后面加上[],即lst[start:stop:step]
#start和stop是左闭右开

print(id(lst))
print(id(lst2))
#切出来的列表是一个新列表

print(lst[1:4])
print(lst[1:4:])
#步长默认为1

print(lst[:4:2])
print(lst[2::1])
#start和stop不填或超出范围均默认从头开始/结尾结束


#步长也可以是负数，此时切片为倒序
print(lst[::-1])
print(lst[3::-1])